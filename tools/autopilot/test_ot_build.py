"""ot-build bind stage on a stub runtime pin: only stale nodes run, the R8 tables follow the plan, bad inputs stop before elab."""
import json
import shutil
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import ot_build as OB  # noqa: E402

STUB_BIND = r'''
import json, os, sys
from pathlib import Path
a = sys.argv[1:]
cmd, plan = a[0], a[1]
if os.environ.get("STUB_EXPECT_REMAP"):
    assert os.environ.get("OT_PLAN_REMAP_BASE") == os.environ["STUB_EXPECT_REMAP"]
out = Path(a[a.index("--out") + 1])
ab = json.loads(Path(a[a.index("--asbuilt") + 1]).read_text())
open(os.environ["STUB_LOG"], "a").write("bind.py " + cmd + " J=" + os.environ.get("OT_BIND_EMIT_J", "") + "\n")
out.mkdir(parents=True, exist_ok=True)
P = json.loads(Path(plan).read_text())
if cmd == "elab":
    (out / "asbuilt.json").write_text(json.dumps({"top": ab["top"]}))
    (out / "asbuilt_sources.json").write_text("[]")
elif cmd == "r8-prepass":
    (out / "bus_groups.json").write_text(Path(os.environ["STUB_BG"]).read_text() if os.environ.get("STUB_BG") else json.dumps({"depth": P["depth"]}))
elif cmd == "bind":
    t = json.loads(Path(ab["land_r8"]).read_text()) if ab.get("land_r8") else {"depth": P["depth"]}
    x = json.loads(Path(ab["land_r8_extra"][0]).read_text()) if ab.get("land_r8_extra") else {"depth": P["depth"]}
    errs = [] if t["depth"] == P["depth"] == x["depth"] else ["R8_STALE x bit 0: bound %d, table %d" % (P["depth"], t["depth"])]
    errs += ["EMIT gap"] if P.get("bad") else []
    (out / "rtl").mkdir(exist_ok=True)
    (out / "rtl" / "t.sv").write_text("// depth %d\n" % P["depth"])
    if os.environ.get("STUB_NOREPORT"):
        sys.exit(0)
    (out / "bind_report.json").write_text(json.dumps({"n_errors": len(errs), "errors": errs}))
    sys.exit(1 if errs else 0)
'''
STUB_PGP = r'''
import json, sys
from pathlib import Path
a = sys.argv[1:]
plan = json.loads(Path(a[a.index("--plan") + 1]).read_text())
known = json.loads((Path(__file__).parent / "schema_keys.json").read_text())
f = ["FAIL SCHEMA-UNKNOWN-KEY '%s' x1 not in %s/tools/die_plan/schema.py" % (k, a[a.index("--tree") + 1]) for k in plan if k not in known]
Path(a[a.index("--json") + 1]).write_text(json.dumps({"findings": f}))
sys.exit(1 if f else 0)


def manifest_paths(ab, manifest_dir, tree):
    return Path(tree), [("rtl_roots", Path(tree) / "rtl", "dir")]
'''.replace("sys.exit(1 if f else 0)", "if __name__ == '__main__':\n    sys.exit(1 if f else 0)").replace(
    "a = sys.argv[1:]\nplan = json", "a = sys.argv[1:]\nif __name__ != '__main__':\n    a = ['--plan', '/dev/null', '--tree', '', '--json', '/dev/null']\nplan = json")
STUB_DERIVE = r'''
import json, sys
from pathlib import Path
a = sys.argv[1:]
import os
bg = json.loads(Path(a[2]).read_text()); t = json.loads(Path(a[a.index("--table") + 1]).read_text())
open(os.environ["STUB_ARGV"], "a").write("derive " + " ".join(a[:1] + a[3:]) + "\n")
if "PIN" in t.get("note", ""):
    if "--pin-pre" not in a:
        print("LAND_R8 PIN MISSING x: deliberate pin but check got no --pin-pre"); sys.exit(2)
    if not json.loads(Path(a[a.index("--pin-pre") + 1]).read_text()).get("good", True):
        print("LAND_R8 PIN MISMATCH"); sys.exit(2)
if os.environ.get("STUB_RECHECK_BAD") and "r8_refresh.py" in Path(os.environ["STUB_LOG"]).read_text():
    sys.exit(1)
sys.exit(0 if bg["depth"] == t["depth"] else 1)
'''
STUB_REFRESH = r'''
import json, os, sys
from pathlib import Path
a = sys.argv[1:]
open(os.environ["STUB_LOG"], "a").write("r8_refresh.py\n")
open(os.environ["STUB_ARGV"], "a").write("refresh " + " ".join(a[3:]) + "\n")
bg = json.loads(Path(a[1]).read_text())
ab = json.loads(Path(a[a.index("--asbuilt") + 1]).read_text()); root = Path(a[a.index("--root") + 1])
for p in [Path(a[2])] + [Path(x) if Path(x).is_absolute() else root / x for x in ab.get("land_r8_extra", [])]:
    d = json.loads(p.read_text()); d["depth"] = bg["depth"]
    tmp = p.with_name(p.name + ".tmp"); tmp.write_text(json.dumps(d)); os.replace(tmp, p)
print("R8_REFRESH OK table", a[2])
'''
STUB_OK = "import os, sys\nopen(os.environ['STUB_LOG'], 'a').write(os.path.basename(sys.argv[0]) + '\\n')\n"


def repo_file(name):
    for p in (HERE / name, HERE.parent / "autopilot" / name):
        if p.is_file():
            return p
    pytest.skip(f"{name} not next to the test")


@pytest.fixture
def env(tmp_path, monkeypatch):
    monkeypatch.setenv("OT_BUILD_HASH_CACHE", "off")
    monkeypatch.setenv("STUB_LOG", str(tmp_path / "calls.log"))
    monkeypatch.setenv("STUB_ARGV", str(tmp_path / "argv.log"))
    rt = tmp_path / "rt" / "abcdef012345"
    dp = rt / "tools" / "die_plan"
    dp.mkdir(parents=True)
    (rt / "tools" / "autopilot").mkdir()
    shutil.copy(repo_file("rt_launch_tree.sh"), rt / "tools" / "autopilot" / "rt_launch_tree.sh")
    for n, s in (("bind.py", STUB_BIND), ("plan_gate_pre.py", STUB_PGP), ("land_r8_derive.py", STUB_DERIVE), ("r8_refresh.py", STUB_REFRESH),
                 ("lane_asbuilt_latency.py", STUB_OK), ("bound_param_check.py", STUB_OK)):
        (dp / n).write_text(s)
    (dp / "schema_keys.json").write_text(json.dumps(["die", "depth", "partition_types", "bad"]))
    src = tmp_path / "src"
    pd = src / "physical" / "die_plan" / "d" / "plan_of_record"
    (pd / "inputs").mkdir(parents=True)
    (src / "rtl").mkdir()
    (src / "rtl" / "m.sv").write_text("module m; endmodule\n")
    (src / "tools").mkdir()
    (pd / "plan.json").write_text(json.dumps({"die": {"name": "d"}, "depth": 3, "partition_types": {
        "t": {"outline_um": [100, 50], "clock": {"tap_um": [50, 25], "taps": [{"name": "a", "xy": [10, 10]}]}}}}))
    (pd / "r8.json").write_text(json.dumps({"die": "d", "depth": 3}))
    (pd / "inputs" / "x.json").write_text(json.dumps({"depth": 3}))
    (pd / "asbuilt.json").write_text(json.dumps({"top": "m", "base": "../../../..", "land_align": "r8", "rtl_roots": ["rtl"],
                                                "land_r8": "physical/die_plan/d/plan_of_record/r8.json",
                                                "land_r8_extra": ["physical/die_plan/d/plan_of_record/inputs/x.json"]}))
    return dict(tmp=tmp_path, rt=rt, src=src, pd=pd, root=tmp_path / "ob")


def run(e, plan=None, extra=()):
    argv = ["bind", "--tree", str(e["src"]), "--plan", str(plan or e["pd"] / "plan.json"), "--asbuilt", str(e["pd"] / "asbuilt.json"),
            "--out-root", str(e["root"]), "--rt", str(e["rt"]), "--emit-j", "4"] + list(extra)
    return OB.main(argv)


def calls(e, clear=True):
    p = e["tmp"] / "calls.log"
    s = p.read_text().split("\n")[:-1] if p.exists() else []
    if clear and p.exists():
        p.unlink()
    return s


def seal(e):
    (e["src"] / ".src-manifest.sha256").write_text("5" * 64 + "\n")


def test_remap_base_change_rechecks_pre(env):
    base = env["tmp"] / "remap.json"
    base.write_text("{}")
    args = ["--remap-base", str(base), "--upto", "pre"]
    assert run(env, extra=args) == 0
    assert len(list(env["root"].glob("b_*/.ot-build/logs/pre.log"))) == 1
    base.write_text('{"depth": 2}')
    assert run(env, extra=args) == 0
    logs = list(env["root"].glob("b_*/.ot-build/logs/pre.log"))
    assert len(logs) == 2
    assert all(f"--remap-base {base}" in p.read_text() for p in logs)


def test_in_bind_pre_inherits_remap_base(env, monkeypatch):
    base = env["tmp"] / "remap.json"
    base.write_text("{}")
    monkeypatch.setenv("OT_PLAN_REMAP_BASE", "stale.json")
    monkeypatch.setenv("STUB_EXPECT_REMAP", str(base))
    assert run(env, extra=["--remap-base", str(base)]) == 0
    assert any(line.startswith("bind.py bind ") for line in calls(env))


def test_first_build_then_fresh(env, capsys):
    assert run(env) == 0
    assert calls(env) == ["bind.py elab J=", "bind.py r8-prepass J=", "bind.py bind J=4", "lane_asbuilt_latency.py", "bound_param_check.py"]
    out = capsys.readouterr().out
    assert "OT-BUILD OUT " in out and "OT-BUILD EFFECTIVE " in out
    assert run(env) == 0 and calls(env) == []
    assert run(env, extra=["--status"]) == 0 and calls(env) == []


def test_plan_row_change_adopts_elab_and_refreshes_stale_tables_outside_a_sealed_tree(env, capsys):
    seal(env)
    assert run(env) == 0
    calls(env)
    capsys.readouterr()
    od = env["tmp"] / "delta"
    assert OB.main(["plan-overlay", "--from", str(env["pd"]), "--to", str(od), "--copy", "plan.json"]) == 0
    p = json.loads((od / "plan.json").read_text())
    p["depth"] = 4                                        # the row change moves a bound depth: the carried tables (3) are stale
    (od / "plan.json").write_text(json.dumps(p))
    assert run(env, plan=od / "plan.json", extra=["--status"]) == 3 and calls(env) == []
    assert run(env, plan=od / "plan.json") == 0
    assert calls(env) == ["bind.py r8-prepass J=", "r8_refresh.py", "bind.py bind J=4", "lane_asbuilt_latency.py", "bound_param_check.py"]
    out = capsys.readouterr().out
    assert "elab adopted from" in out and "R8 tables were STALE" in out
    eff = json.loads([ln for ln in out.splitlines() if ln.startswith("OT-BUILD EFFECTIVE ")][-1].split(" ", 2)[2])
    assert "/.ot-build/plan/" in eff["asbuilt"] and eff["rc"] == 0
    ab = json.loads(Path(eff["asbuilt"]).read_text())
    assert json.loads(Path(ab["land_r8"]).read_text())["depth"] == 4 and json.loads(Path(ab["land_r8_extra"][0]).read_text())["depth"] == 4
    assert json.loads((env["pd"] / "r8.json").read_text())["depth"] == 3            # the sealed tree is untouched
    assert json.loads((env["pd"] / "inputs" / "x.json").read_text())["depth"] == 3
    assert len(list(env["root"].glob("b_*"))) == 2                                 # the first plan's bind is still there
    assert run(env, plan=od / "plan.json") == 0 and calls(env) == []


def test_unsealed_lane_tree_tables_refreshed_in_place(env, capsys):
    p = json.loads((env["pd"] / "plan.json").read_text())
    p["depth"] = 5
    (env["pd"] / "plan.json").write_text(json.dumps(p))
    assert run(env) == 0
    assert "r8_refresh.py" in calls(env)
    assert json.loads((env["pd"] / "r8.json").read_text())["depth"] == 5
    assert "in place" in capsys.readouterr().out


def test_unknown_plan_key_refused_before_elab(env, capsys):
    p = json.loads((env["pd"] / "plan.json").read_text())
    p["band_fixed_um"] = 1
    (env["pd"] / "plan.json").write_text(json.dumps(p))
    assert run(env) == 1
    assert calls(env) == []
    out = capsys.readouterr().out
    assert "SCHEMA-UNKNOWN-KEY 'band_fixed_um'" in out and "runtime pin rt/abcdef012345" in out and "nothing was elaborated" in out


def test_tap_outside_outline_refused_before_elab(env, capsys):
    p = json.loads((env["pd"] / "plan.json").read_text())
    p["partition_types"]["t"]["clock"]["taps"].append({"name": "b", "xy": [130.5, 10]})
    (env["pd"] / "plan.json").write_text(json.dumps(p))
    assert run(env) == 1 and calls(env) == []
    assert "FAIL TAPS type t: 1 clock.taps point(s) outside the outline 100 x 50 um (first: 130.5,10)" in capsys.readouterr().out


def test_failed_bind_is_not_stamped_and_reruns(env, capsys):
    p = json.loads((env["pd"] / "plan.json").read_text())
    p["bad"] = True
    (env["pd"] / "plan.json").write_text(json.dumps(p))
    assert run(env) == 1
    assert calls(env)[-1] == "bind.py bind J=4"
    assert "bind.py rc=1" in capsys.readouterr().out
    assert run(env) == 1 and calls(env) == ["bind.py bind J=4"]                    # elab / r8 are fresh, the bind runs again


def test_rtl_change_in_unsealed_tree_restales_elab(env):
    assert run(env) == 0
    calls(env)
    (env["src"] / "rtl" / "m.sv").write_text("module m; wire x; endmodule\n")
    assert run(env) == 0
    assert calls(env)[0] == "bind.py elab J="


def test_taps_findings_shapes():
    plan = {"partition_types": {"a": {"outline_um": [10, 10], "clock": {"tap_um": [5, 5], "added_taps": [[1, 1], [11, 1]]},
                                      "reset": {"local_taps_um": [[0, 0], [10, 10]], "tap_um": [5, -1]}},
                                "b": {"clock": {"tap_um": [99, 99]}}}}
    f = OB.taps_findings(plan)
    assert len(f) == 2 and "clock.added_taps" in f[0] and "reset.tap_um" in f[1]


def test_runtime_pin_move_without_bind_tool_change_keeps_everything_fresh(env):
    assert run(env) == 0
    calls(env)
    rt2 = env["tmp"] / "rt" / "fedcba987654"
    shutil.copytree(env["rt"], rt2)
    (rt2 / "tools" / "autopilot" / "unrelated.py").write_text("x = 1\n")
    (rt2 / "tools" / "die_plan" / "test_something.py").write_text("x = 1\n")        # not in any tool's import closure
    env2 = dict(env, rt=rt2)
    assert run(env2) == 0 and calls(env) == []
    rt3 = env["tmp"] / "rt" / "0123456789ab"                                         # an rt snapshot is immutable: a third one
    shutil.copytree(env["rt"], rt3)
    (rt3 / "tools" / "die_plan" / "helper.py").write_text("x = 1\n")
    (rt3 / "tools" / "die_plan" / "bind.py").write_text("import os, sys\nsys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))\nimport helper\n" + (env["rt"] / "tools" / "die_plan" / "bind.py").read_text())
    assert run(dict(env, rt=rt3)) == 0
    assert calls(env)[0] == "bind.py elab J="                                      # a tool the bind loads changed: new OUT, rebuilt


def test_tool_closure(tmp_path):
    d = tmp_path / "tools" / "die_plan"
    d.mkdir(parents=True)
    (d / "a.py").write_text("import b\ndef f():\n    from c import g\n    import importlib\n    importlib.import_module('e')\n")
    for n in ("b", "c", "d", "e", "test_a"):
        (d / f"{n}.py").write_text("")
    (d / "cells.tcl").write_text("")
    assert OB.tool_closure(tmp_path, ["a.py"]) == ["a.py", "b.py", "c.py", "e.py", "cells.tcl"]


STUB_BPC = r'''
import json, os, sys
from pathlib import Path
a = sys.argv[1:]
open(os.environ["STUB_LOG"], "a").write("bound_param_check.py\n")
errs = [e for e in os.environ.get("STUB_BPC_ERRS", "").split("|") if e]
Path(a[a.index("--json") + 1]).write_text(json.dumps({"errors": errs}))
sys.exit(1 if errs else 0)
'''


def test_bpc_blocks_only_findings_in_the_kit_types_rtl(env, capsys, monkeypatch):
    (env["rt"] / "tools" / "die_plan" / "bound_param_check.py").write_text(STUB_BPC)
    p = json.loads((env["pd"] / "plan.json").read_text())
    p["partition_types"]["t"]["module"] = "t_part"
    (env["pd"] / "plan.json").write_text(json.dumps(p))
    other = "BOUND-PARAM kv3_pc__cl5.S_cfg: passed by top.sv:pc_EN_0; no definition in the tree declares it (results/x/kv3_pc__cl5.sv)"
    monkeypatch.setenv("STUB_BPC_ERRS", other)
    assert run(env, extra=["--type", "t"]) == 0                                    # die-top finding: advisory (publish gate rule)
    assert "ADVISORY BOUND-PARAM kv3_pc__cl5.S_cfg" in capsys.readouterr().out
    calls(env)
    own = "BOUND-PARAM ring.LITE: passed by t_part.sv:u_ring; no definition in the tree declares it (rtl/ring.sv)"
    monkeypatch.setenv("STUB_BPC_ERRS", other + "|" + own)
    assert run(env, extra=["--type", "t", "--force", "bpc"]) == 1                  # the kit type's own RTL: blocks
    out = capsys.readouterr().out
    assert "BLOCK BOUND-PARAM ring.LITE" in out and "ADVISORY BOUND-PARAM kv3_pc__cl5" in out
    assert run(env, extra=["--force", "bpc"]) == 0                                 # no kit type named: advisory, like the publish gate


def test_bpc_hits():
    mods = {"kv3_io_cor_v1_part"}
    assert OB.bpc_hits("BOUND-PARAM kv3_io_cor_v1_part.W: passed by top.sv:u0; no definition", mods)
    assert OB.bpc_hits("BOUND-PARAM ring.LITE: passed by kv3_io_cor_v1_part.sv:u_r, x.sv:y; no definition", mods)
    assert not OB.bpc_hits("BOUND-PARAM kv3_pc.S: passed by top.sv:pc; no definition in the tree declares it (r/kv3_io_cor_v1_part.sv)", mods)



def test_bind_without_new_report_is_stale_not_the_old_result(env, capsys, monkeypatch):
    """BIND-REPORT-STALE-1123 (KV K3e): the bind of the same OUT ends without writing OUT/bind_report.json; the clean report of
    the previous run is put aside at run start and never read as this run's result"""
    assert run(env) == 0
    out = next(env["root"].glob("b_*"))
    assert json.loads((out / "bind_report.json").read_text())["n_errors"] == 0
    calls(env)
    capsys.readouterr()
    monkeypatch.setenv("STUB_NOREPORT", "1")
    assert run(env, extra=["--force", "bind"]) == 1
    assert calls(env)[-1] == "bind.py bind J=4"
    o = capsys.readouterr().out
    assert "BIND-REPORT-STALE" in o and "no report from this bind run" in o
    assert [out] == list(env["root"].glob("b_*"))
    assert not (out / "bind_report.json").exists() and (out / "bind_report.json.prev").exists()


def test_probe_without_new_report_is_stale(env, capsys, monkeypatch):
    assert run(env, extra=["--only-types", "t"]) == 0
    probe = next(env["root"].glob("b_*/probe_*"))
    assert json.loads((probe / "bind_report.json").read_text())["n_errors"] == 0
    capsys.readouterr()
    monkeypatch.setenv("STUB_NOREPORT", "1")
    assert run(env, extra=["--only-types", "t"]) == 1
    assert "BIND-REPORT-STALE" in capsys.readouterr().out
    assert [probe] == list(env["root"].glob("b_*/probe_*")) and (probe / "bind_report.json.prev").exists()


def _argv(e):
    p = e["tmp"] / "argv.log"
    return p.read_text().splitlines() if p.exists() else []


def _pin_setup(e, good=True, note="DIE-QC-102 PIN pin_r8_v2.py extra=0"):
    (e["pd"] / "r8.json").write_text(json.dumps({"die": "d", "depth": 3, "note": note, "members": []}))
    pre = e["tmp"] / "pre.json"
    pre.write_text(json.dumps({"depth": 3, "good": good, "members": []}))
    return str(pre)


def test_r8_pin_flags_reach_check_and_refresh(env):
    pre = _pin_setup(env)
    plan = env["tmp"] / "plan4.json"
    plan.write_text(json.dumps({**json.loads((env["pd"] / "plan.json").read_text()), "depth": 4}))
    run(env, plan=plan, extra=["--upto", "r8", "--r8-pin-pre", pre, "--r8-pin-extra", "0"])
    lines = _argv(env)
    assert lines[0].startswith("derive check --table ") and lines[0].endswith(f"--pin-pre {pre} --pin-extra 0")
    assert lines[1].startswith("refresh ") and f"--pin-pre {pre} --pin-extra 0" in lines[1]


def test_r8_pin_absent_argv_unchanged(env):
    assert run(env, extra=["--upto", "r8"]) == 0
    lines = _argv(env)
    assert len(lines) == 1 and lines[0].startswith("derive check --table ") and "--pin" not in lines[0]


def test_r8_pin_missing_names_the_flags(env, capsys):
    _pin_setup(env)
    assert run(env, extra=["--upto", "r8"]) != 0
    err = capsys.readouterr()
    assert "--r8-pin-pre" in err.out + err.err and "--r8-pin-extra" in err.out + err.err


def test_r8_pin_pre_mismatch_fails_check(env, capsys):
    pre = _pin_setup(env, good=False)
    assert run(env, extra=["--upto", "r8", "--r8-pin-pre", pre, "--r8-pin-extra", "0"]) != 0
    assert "PIN MISMATCH" in "".join(capsys.readouterr())


def _stub_pin_run(env, pre, *flags, depth=3):
    plan = env["tmp"] / "plan_p.json"
    plan.write_text(json.dumps({**json.loads((env["pd"] / "plan.json").read_text()), "depth": depth}))
    return run(env, plan=plan, extra=["--upto", "r8", *flags])


def test_r8_pin_refresh_is_rechecked_with_the_same_pin(env, monkeypatch, capsys):
    pre = _pin_setup(env)
    monkeypatch.setenv("STUB_RECHECK_BAD", "1")
    assert _stub_pin_run(env, pre, "--r8-pin-pre", pre, "--r8-pin-extra", "0", depth=4) != 0
    out = "".join(capsys.readouterr())
    assert "pin re-check failed" in out
    assert [l for l in _argv(env) if l.startswith("derive check")][-1].endswith(f"--pin-pre {pre} --pin-extra 0")
    assert len([l for l in _argv(env) if l.startswith("derive check")]) == 2


def test_r8_pin_refresh_recheck_passes_when_clean(env):
    pre = _pin_setup(env)
    assert _stub_pin_run(env, pre, "--r8-pin-pre", pre, "--r8-pin-extra", "0", depth=4) == 0
    assert len([l for l in _argv(env) if l.startswith("derive check")]) == 2


def test_r8_pin_flags_on_plain_table_refused(env, capsys):
    pre = _pin_setup(env, note="plain")
    assert _stub_pin_run(env, pre, "--r8-pin-pre", pre, "--r8-pin-extra", "0") != 0
    assert "declares no deliberate pin" in "".join(capsys.readouterr())
    assert _argv(env) == [] and not (env["tmp"] / "calls.log").read_text().count("r8_refresh")


def test_r8_pin_pre_path_preflight(env, capsys):
    _pin_setup(env)
    assert _stub_pin_run(env, None, "--r8-pin-pre", str(env["tmp"] / "nope.json"), "--r8-pin-extra", "0") != 0
    assert "not a readable file" in "".join(capsys.readouterr()) and _argv(env) == []


def test_r8_pin_sha_named_in_note_matches_raw_or_canonical_or_warns(env, capsys):
    import gzip, hashlib
    pre = _pin_setup(env)
    good = hashlib.sha256(Path(pre).read_bytes()).hexdigest()
    _pin_setup(env, note=f"pin_r8_v2.py extra=0 pre_sha256={good}")
    assert _stub_pin_run(env, pre, "--r8-pin-pre", pre, "--r8-pin-extra", "0") == 0
    assert "matches the note's pre_sha256 (raw file bytes)" in "".join(capsys.readouterr())
    # canonical form: the same members re-serialised / gzipped match pre_members_sha256 although the raw bytes differ
    canon = OB.r8_members_sha(json.loads(Path(pre).read_text())["members"])
    _pin_setup(env, note=f"pin_r8_v2.py extra=0 pre_sha256={'0' * 64} pre_members_sha256={canon}")
    regz = env["tmp"] / "pre_re.json.gz"
    regz.write_bytes(gzip.compress(json.dumps(json.loads(Path(pre).read_text()), indent=3).encode()))
    assert _stub_pin_run(env, pre, "--r8-pin-pre", str(regz), "--r8-pin-extra", "0") == 0
    assert "matches the note's pre_members_sha256 (canonical member list)" in "".join(capsys.readouterr())
    # neither sha matches but every su-lane pad equals: WARN naming both and continue
    other = env["tmp"] / "other.json"
    other.write_text(json.dumps({"members": [dict(id="n", sink="s", sink_part="p_core", sink_port="x", sink_bits=[[0, 1]], source="u.y", pad=0)]}))
    assert _stub_pin_run(env, pre, "--r8-pin-pre", str(other), "--r8-pin-extra", "0") == 0
    out = "".join(capsys.readouterr())
    assert "WARNING R8 pin" in out and "raw sha256" in out and "canonical members sha256" in out and "pre_members_sha256" in out


def test_r8_pin_extra_must_match_note(env, capsys):
    pre = _pin_setup(env, note="pin_r8_v2.py extra=2")
    assert _stub_pin_run(env, pre, "--r8-pin-pre", pre, "--r8-pin-extra", "0") != 0
    assert "differs from the extra=2" in "".join(capsys.readouterr())
    assert _stub_pin_run(env, pre, "--r8-pin-pre", pre, "--r8-pin-extra", "2") == 0


# ---- the REAL land_r8_derive.py / r8_refresh.py / pin_r8_v2.py on a small R8 fixture (12 slice r_d lanes + an su-lane sink) ----
_SL = ["W5", "W4", "W3", "W2", "W1", "W0", "E0", "E1", "E2", "E3", "E4", "E5"]
_RAW = {"die": {"name": "t"}, "partitions": [{"name": "hc", "type": "th"}], "depth": 3, "partition_types": {}}


def _m(port, bits, src, bound, lane):
    return dict(sink_port=port, sink_bits=bits, source=src, source_bits=bits, asbuilt_stages=0, bound_stages=bound, landed_stages=bound, lane=lane)


def _bg(su_bound, r0=4):
    land = []
    for s in _SL:
        lane = f"sl_{s}_st_a__x_st_a_ctl"
        land.append(dict(sink=f"dvs_{s}.u_core.u_sub.u_ctl", sink_part=f"sl_{s}_ctl", src_part=f"sl_{s}_st_a",
                         members=[_m("r_d", [[0, 255]], f"u_{s}.d", r0, lane)]))
        land.append(dict(sink=f"dvs_{s}.u_core.u_sub.u_ctl", sink_part=f"sl_{s}_ctlb", src_part=f"sl_{s}_st_b",
                         members=[_m("r_d", [[256, 511]], f"u_{s}.d2", 1, f"sl_{s}_st_b__x_st_b_ctl")]))
    land.append(dict(sink="u_su", sink_part="x_su_l0", src_part="tap", members=[_m("x", [[0, 7]], "u_tap.x", su_bound, "Ls")]))
    land.append(dict(sink="u_su2", sink_part="y_other", src_part="tap", members=[_m("x", [[0, 7]], "u_tap.x", 5, "Ls2")]))
    rep = [dict(source="u_tap.x", source_bits=[[0, 7]], asbuilt_stages=0, sink_parts=["x_su_l0", "y_other"])]
    return dict(die="t", landing=land, replica=rep)


@pytest.fixture
def real(env, monkeypatch):
    import sys as _s
    dpd = repo_file("land_r8_derive.py").parent if (HERE / "land_r8_derive.py").is_file() else HERE.parent / "die_plan"
    if not (dpd / "land_r8_derive.py").is_file():
        pytest.skip("tools/die_plan not next to the test")
    dst = env["rt"] / "tools" / "die_plan"
    for f in dpd.glob("*.py"):
        if f.name not in ("bind.py", "plan_gate_pre.py", "lane_asbuilt_latency.py", "bound_param_check.py") and not f.name.startswith("test_"):
            shutil.copy(f, dst / f.name)
    _s.path.insert(0, str(dpd))
    import r8, pin_r8_v2 as P
    monkeypatch.setitem(env, "r8", r8)
    monkeypatch.setitem(env, "P", P)
    (dst / "schema_keys.json").write_text(json.dumps(["die", "depth", "partition_types", "bad", "partitions"]))
    ab = json.loads((env["pd"] / "asbuilt.json").read_text())
    ab.pop("land_r8_extra")
    (env["pd"] / "asbuilt.json").write_text(json.dumps(ab))
    plan = env["tmp"] / "plan_real.json"
    plan.write_text(json.dumps(_RAW))

    def table(g, tag):
        env["r8"].configure()
        p, _ = env["r8"].write_pads(_RAW, g, env["tmp"] / tag, "all")
        return json.loads(p.read_text())

    def setup(table_bg, pre_bg, extra=2, pin=True):
        pre = table(pre_bg, "pre")
        pre_p = env["tmp"] / "pre_real.json"
        pre_p.write_text(json.dumps(pre))
        t = table(table_bg, "cur")
        if pin:
            t = env["P"].apply_pin(t, pre, extra, log=lambda *a: None)
        (env["pd"] / "r8.json").write_text(json.dumps(t))
        return str(pre_p)

    def go(g, *flags):
        bgp = env["tmp"] / "bg_real.json"
        bgp.write_text(json.dumps(g))
        monkeypatch.setenv("STUB_BG", str(bgp))
        return run(env, plan=plan, extra=["--upto", "r8", *flags])

    env.update(setup=setup, go=go, plan=plan)
    return env


def _eff(e):
    return json.loads(next(e["root"].glob("b_*/.ot-build/effective.json")).read_text())["r8"]


def test_real_pinned_table_right_pre_and_extra_checks_clean(real):
    pre = real["setup"](_bg(4), _bg(2))
    assert real["go"](_bg(4), "--r8-pin-pre", pre, "--r8-pin-extra", "2") == 0
    assert _eff(real) == "carried table equals the derivation"


def test_real_pinned_table_stale_bus_groups_refresh_keeps_pin_and_rechecks(real):
    pre = real["setup"](_bg(4), _bg(2))
    assert real["go"](_bg(4, r0=5), "--r8-pin-pre", pre, "--r8-pin-extra", "2") == 0
    assert _eff(real).startswith("refreshed")
    assert "pin_r8_v2.py extra=2" in json.loads((real["pd"] / "r8.json").read_text())["note"]


def test_real_wrong_extra_stops_before_healing(real, capsys):
    pre = real["setup"](_bg(4), _bg(2), extra=2)
    before = (real["pd"] / "r8.json").read_text()
    assert real["go"](_bg(4), "--r8-pin-pre", pre, "--r8-pin-extra", "0") != 0
    assert "differs from the extra=2" in "".join(capsys.readouterr())
    assert (real["pd"] / "r8.json").read_text() == before


def test_real_wrong_pre_with_sha_named_in_note_stops(real, capsys):
    import hashlib
    pre = real["setup"](_bg(4), _bg(2))
    good = hashlib.sha256(Path(pre).read_bytes()).hexdigest()
    t = json.loads((real["pd"] / "r8.json").read_text())
    t["note"] += f" pre_sha256={good}"
    (real["pd"] / "r8.json").write_text(json.dumps(t))
    wrong = real["tmp"] / "wrong_pre.json"
    wrong.write_text(json.dumps(real["r8"].write_pads(_RAW, _bg(3), real["tmp"] / "wp", "all") and
                                json.loads(next((real["tmp"] / "wp").glob("*.json")).read_text())))
    before = (real["pd"] / "r8.json").read_text()
    assert real["go"](_bg(4), "--r8-pin-pre", str(wrong), "--r8-pin-extra", "2") != 0
    assert "not the pre table this land_r8 table was pinned with" in "".join(capsys.readouterr())
    assert (real["pd"] / "r8.json").read_text() == before


def test_real_pin_flags_on_plain_table_refused_and_table_untouched(real, capsys):
    pre = real["setup"](_bg(4), _bg(2), pin=False)
    before = (real["pd"] / "r8.json").read_text()
    assert real["go"](_bg(4), "--r8-pin-pre", pre, "--r8-pin-extra", "2") != 0
    assert "declares no deliberate pin" in "".join(capsys.readouterr())
    assert (real["pd"] / "r8.json").read_text() == before
    assert real["go"](_bg(4)) == 0                       # no flags: plain table checks clean, as before


def test_real_missing_pre_path_is_a_clear_error_not_a_traceback(real, capsys):
    real["setup"](_bg(4), _bg(2))
    assert real["go"](_bg(4), "--r8-pin-pre", str(real["tmp"] / "nope.json"), "--r8-pin-extra", "2") != 0
    out = "".join(capsys.readouterr())
    assert "not a readable file" in out and "Traceback" not in out


def test_real_pinned_table_without_flags_names_them(real, capsys):
    real["setup"](_bg(4), _bg(2))
    assert real["go"](_bg(4)) != 0
    assert "--r8-pin-pre" in "".join(capsys.readouterr())


def test_r8_pin_extra_without_pre_refused(env, capsys):
    _pin_setup(env)
    assert _stub_pin_run(env, None, "--r8-pin-extra", "0") != 0
    assert "without --r8-pin-pre" in "".join(capsys.readouterr()) and _argv(env) == []


def test_real_wrong_pre_without_sha_stops_on_su_pads_before_any_refresh(real, capsys):
    real["setup"](_bg(4), _bg(2))
    wrong = real["tmp"] / "wrong_pre2.json"
    wrong.write_text(json.dumps(real["r8"].write_pads(_RAW, _bg(3), real["tmp"] / "wp2", "all") and
                                json.loads(next((real["tmp"] / "wp2").glob("*.json")).read_text())))
    before = (real["pd"] / "r8.json").read_text()
    assert real["go"](_bg(4, r0=5), "--r8-pin-pre", str(wrong), "--r8-pin-extra", "2") != 0     # stale bus_groups: a refresh WOULD run
    out = "".join(capsys.readouterr())
    assert "not the pre table this land_r8 table was pinned with" in out and "first 3:" in out and "su-lane members" in out
    assert "nothing was refreshed" in out
    assert (real["pd"] / "r8.json").read_text() == before


def test_real_pinning_writes_pre_sha256_and_the_next_run_checks_by_sha(real, capsys):
    import hashlib
    pre = real["setup"](_bg(4), _bg(2))
    import land_r8_derive as D
    text = D.pinned(json.dumps(json.loads((real["pd"] / "r8.json").read_text())), pre, 2)
    sha = hashlib.sha256(Path(pre).read_bytes()).hexdigest()
    assert f"pre_sha256={sha}" in json.loads(text)["note"]
    (real["pd"] / "r8.json").write_text(text)
    assert real["go"](_bg(4), "--r8-pin-pre", pre, "--r8-pin-extra", "2") == 0
    assert real["go"](_bg(4, r0=5), "--r8-pin-pre", pre, "--r8-pin-extra", "2") == 0
    assert f"pre_sha256={sha}" in json.loads((real["pd"] / "r8.json").read_text())["note"]     # the refresh keeps writing it


def test_real_recompressed_pre_sha_differs_but_pads_equal_runs_with_warning(real, capsys):
    import gzip
    pre = real["setup"](_bg(4), _bg(2))
    import land_r8_derive as D
    text = D.pinned(json.dumps(json.loads((real["pd"] / "r8.json").read_text())), pre, 2)
    (real["pd"] / "r8.json").write_text(text)
    note = json.loads(text)["note"]
    assert "pre_sha256=" in note and "pre_members_sha256=" in note
    gz = real["tmp"] / "pre_real.json.gz"
    gz.write_bytes(gzip.compress(json.dumps(json.loads(Path(pre).read_text()), indent=1).encode()))
    assert real["go"](_bg(4), "--r8-pin-pre", str(gz), "--r8-pin-extra", "2") == 0
    assert "matches the note's pre_members_sha256" in "".join(capsys.readouterr())


def test_canonical_sha_twins_agree_and_ignore_order_and_format(real):
    P = real["P"]
    t = json.loads((real["pd"] / "r8.json").read_text()) if False else {"members": [{"id": "b", "pad": 1}, {"id": "a", "pad": 2}]}
    u = {"members": list(reversed(t["members"]))}
    assert OB.r8_members_sha(t["members"]) == P.members_sha(t) == P.members_sha(u) == OB.r8_members_sha(u["members"])
    assert P.members_sha(t) != P.members_sha({"members": [{"id": "a", "pad": 3}, {"id": "b", "pad": 1}]})


def _pad_fixture(env, pre_members, table_members):
    (env["pd"] / "r8.json").write_text(json.dumps({"die": "d", "depth": 3, "note": "pin_r8_v2.py extra=0", "members": table_members}))
    pre = env["tmp"] / "pre.json"
    pre.write_text(json.dumps({"depth": 3, "members": pre_members}))
    return str(pre)


def _su(i, pad, source="u.x$1"):
    return dict(id=i, sink="u_su", sink_part="p_su_l0", sink_port="x", sink_bits=[[0, 7]], source=source, pad=pad)


def test_pre_lacking_a_carried_su_lane_member_is_a_mismatch(env, capsys):
    pre = _pad_fixture(env, [_su("a", 1)], [_su("a", 1), dict(_su("b", 1), sink="u_su2", id="b")])
    assert _stub_pin_run(env, pre, "--r8-pin-pre", pre, "--r8-pin-extra", "0") != 0
    out = "".join(capsys.readouterr())
    assert "1 of 2 su-lane members" in out and "pre pad None" in out


def test_source_dollar_n_suffix_is_ignored_in_the_member_key(env):
    pre = _pad_fixture(env, [_su("a", 1, source="u.x$2")], [_su("a", 1, source="u.x$1")])
    assert _stub_pin_run(env, pre, "--r8-pin-pre", pre, "--r8-pin-extra", "0") == 0


def test_unreadable_pre_or_table_is_an_error_not_swallowed(env, capsys):
    pre = _pad_fixture(env, [_su("a", 1)], [_su("a", 1)])
    Path(pre).write_text("{not json")
    assert _stub_pin_run(env, pre, "--r8-pin-pre", pre, "--r8-pin-extra", "0") != 0
    assert "cannot be read as an R8 table" in "".join(capsys.readouterr())
    Path(pre).write_text(json.dumps({"depth": 3}))              # readable JSON without members
    assert _stub_pin_run(env, pre, "--r8-pin-pre", pre, "--r8-pin-extra", "0") != 0
    assert "cannot be read as an R8 table" in "".join(capsys.readouterr())


def test_pin_r8_v2_cli_writes_both_shas(real, tmp_path):
    import hashlib, subprocess, sys as _sys
    dpd = Path(real["rt"]) / "tools" / "die_plan"
    r8 = real["r8"]
    r8.configure()
    der, _ = r8.write_pads(_RAW, _bg(4), tmp_path / "d", "all")
    prep, _ = r8.write_pads(_RAW, _bg(2), tmp_path / "p", "all")
    out = tmp_path / "out.json"
    subprocess.run([_sys.executable, "-I", str(dpd / "pin_r8_v2.py"), str(der), str(prep), str(out), "2"], check=True, capture_output=True)
    note = json.loads(out.read_text())["note"]
    assert f"pre_sha256={hashlib.sha256(prep.read_bytes()).hexdigest()}" in note
    assert f"pre_members_sha256={real['P'].members_sha(json.loads(prep.read_text()))}" in note


def _decoy_pre(real, r0, tag):
    p = real["tmp"] / f"decoy_{tag}.json"
    t, _ = real["r8"].write_pads(_RAW, _bg(2, r0=r0), real["tmp"] / f"dd_{tag}", "all")
    p.write_text(Path(t).read_text())
    return str(p)


@pytest.mark.parametrize("r0", [5, 10, 14])             # the reviewer's +6 / +10 r_d lo0 decoys: same su-lane pads, different W-slice padding
def test_real_rd_decoy_passes_su_pads_but_stops_on_the_slice_invariant(real, capsys, r0):
    real["setup"](_bg(4), _bg(2))
    decoy = _decoy_pre(real, r0, r0)
    before = (real["pd"] / "r8.json").read_text()
    assert real["go"](_bg(4, r0=5), "--r8-pin-pre", decoy, "--r8-pin-extra", "2") != 0      # stale bus_groups: a refresh WOULD run
    out = "".join(capsys.readouterr())
    assert "slice W5 carried r_d depth difference" in out and "nothing was refreshed" in out
    assert (real["pd"] / "r8.json").read_text() == before


def test_real_warn_path_runs_the_real_check_and_refuses_a_different_pre(real, capsys):
    pre = real["setup"](_bg(4), _bg(2))
    t = json.loads((real["pd"] / "r8.json").read_text())
    t["note"] += f" pre_sha256={'1' * 64} pre_members_sha256={'2' * 64}"          # names a sha no candidate has
    (real["pd"] / "r8.json").write_text(json.dumps(t))
    before = (real["pd"] / "r8.json").read_text()
    other = _decoy_pre(real, 3, "m1")                    # r0 3: the invariant holds, su pads equal, but the pin it yields differs
    assert real["go"](_bg(4), "--r8-pin-pre", other, "--r8-pin-extra", "2") != 0
    out = "".join(capsys.readouterr())
    assert "WARNING R8 pin" in out and "re-pin explicitly" in out
    assert (real["pd"] / "r8.json").read_text() == before
    assert real["go"](_bg(4), "--r8-pin-pre", pre, "--r8-pin-extra", "2") == 0         # the right pre with the wrong shas: warn, check clean, continue
    assert "WARNING R8 pin" in "".join(capsys.readouterr())


def test_pre_with_an_extra_su_lane_member_is_a_key_set_mismatch(env, capsys):
    pre = _pad_fixture(env, [_su("a", 1), dict(_su("b", 1), sink="u_su2", id="b")], [_su("a", 1)])
    assert _stub_pin_run(env, pre, "--r8-pin-pre", pre, "--r8-pin-extra", "0") != 0
    assert "1 of 1 su-lane members" in "".join(capsys.readouterr())


def test_sha_less_note_logs_no_sha_line_at_all(env, capsys):
    pre = _pin_setup(env, note="pin_r8_v2.py extra=0")
    assert _stub_pin_run(env, pre, "--r8-pin-pre", pre, "--r8-pin-extra", "0") == 0
    out = "".join(capsys.readouterr())
    assert "WARNING" not in out and "R8 pin:" not in out and "pre_sha256" not in out


def test_stub_warn_path_stale_check_stops(env, capsys):
    pre = _pin_setup(env, note=f"pin_r8_v2.py extra=0 pre_sha256={'0' * 64}")
    assert _stub_pin_run(env, pre, "--r8-pin-pre", pre, "--r8-pin-extra", "0", depth=4) != 0           # table depth 3 vs plan 4: check rc 1
    assert "re-pin explicitly" in "".join(capsys.readouterr())
