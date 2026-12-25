"""FLOW-RESUME 12-06 gate pre-flight + fork resume: the six leaf row-gate tool / path failures are caught in seconds, before a fork"""
import json
import os
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import gate_preflight as GPF  # noqa: E402
import row_gate as RG  # noqa: E402
import row_keyclash as KC  # noqa: E402


def full_rt(root):
    rt = root / "rt" / "abc123abc123"
    for d in GPF.RT_DIRS:
        (rt / d).mkdir(parents=True)
    for f in GPF.RT_FILES:
        (rt / f).write_text("")
    for m in GPF.GATE_MODULES:
        d = rt / ("tools/autopilot" if m in ("goal_table", "publish_gate") else "tools/die_plan")
        (d / (m + ".py")).write_text("import json\n")
    (rt / "tools/die_plan/gen_phys.py").write_text("import json\nimport goal_table\n")
    return rt


def gate_args(tmp_path, rows, **kw):
    src = tmp_path / "src"
    src.mkdir(exist_ok=True)
    (src / "plan.json").write_text(json.dumps({"a": {"x": 1, "y": 2}, "b": 3}))
    (src / "ab.json").write_text("{}")
    ns = dict(out=str(tmp_path / "gate"), base="plan.json", asbuilt="ab.json", row=rows, env=[], row_meta=None, prior_writes=None, tap_manifest=None,
              native_reset_receipt=None, die_ctree=None, g0_baseline=None, row_id=None, overrides=[], drop_failed_rows=False, rt=None, lane="L",
              src=str(src), die="x", cow=False, preflight_only=False)
    ns.update(kw)
    return type("A", (), ns)(), src


def ops(tmp_path, name, path, old, value):
    f = tmp_path / name
    f.write_text(json.dumps({"ops": [{"op": "replace", "path": path, "old": old, "value": value}]}))
    return f"ops:{f}"


def run(a, src, rt, roots=None):
    return GPF.run(a, [RG.parse_spec(s) for s in a.row], src, rt, dict(os.environ), RG.apply_rows, KC, roots=roots, tmp_root=None)


def by(rec):
    return {c["check"]: c for c in rec["checks"]}


def test_pass_on_a_full_rt_and_clean_rows(tmp_path):
    rt = full_rt(tmp_path)
    a, src = gate_args(tmp_path, [ops(tmp_path, "r1.json", "/a/x", 1, 5), ops(tmp_path, "r2.json", "/b", 3, 4)])
    rec = run(a, src, rt)
    assert rec["verdict"] == "PASS" and by(rec)["keyclash"]["verdict"] == "PASS" and rec["seconds"] < 30


def test_frozen_sparse_tool_copy_fails_rt_full(tmp_path):
    rt = full_rt(tmp_path)
    import shutil
    shutil.rmtree(rt / "tools/autopilot")                      # LEAF-REG rowtools: a copy of a sparse clone without tools/autopilot
    a, src = gate_args(tmp_path, [ops(tmp_path, "r1.json", "/a/x", 1, 5)])
    rec = run(a, src, rt)
    c = by(rec)["rt-full"]
    assert rec["verdict"] == "FAIL" and c["verdict"] == "FAIL" and "tools/autopilot" in c["detail"] and "keyclash" not in by(rec)


def test_row_script_import_that_resolves_nowhere_fails(tmp_path):
    rt = full_rt(tmp_path)
    (rt / "tools/autopilot/goal_table.py").unlink()            # gen_phys imports goal_table: ModuleNotFoundError inside the gate
    (rt / "tools/autopilot/goal_table.py.gone").write_text("")
    row = tmp_path / "ft_band.py"
    row.write_text("import sys\nimport gen_phys\ntry:\n    import optional_thing\nexcept ImportError:\n    pass\n")
    c = GPF.imports_resolve([str(row)], rt)
    assert c["verdict"] == "FAIL" and "goal_table" in c["detail"] and "optional_thing" not in c["detail"]
    (rt / "tools/autopilot/goal_table.py").write_text("")
    assert GPF.imports_resolve([str(row)], rt)["verdict"] == "PASS"


def test_keyclash_without_overrides_fails_before_the_fork_and_overrides_pass(tmp_path, monkeypatch):
    monkeypatch.setenv("OT_STAGE", "2")
    rt = full_rt(tmp_path)
    rows = [ops(tmp_path, "r1.json", "/a/x", 1, 5), ops(tmp_path, "r2.json", "/a/x", 5, 6)]
    a, src = gate_args(tmp_path, rows)
    meta = tmp_path / "meta.json"
    meta.write_text(json.dumps([{"group": 0, "ids": ["R1"], "overrides": []}, {"group": 1, "ids": ["R2"], "overrides": []}]))
    a.row_meta = str(meta)
    rec = run(a, src, rt)
    assert rec["verdict"] == "FAIL" and by(rec)["keyclash"]["verdict"] == "FAIL" and "overrides" in by(rec)["keyclash"]["detail"]
    meta.write_text(json.dumps([{"group": 0, "ids": ["R1"], "overrides": []}, {"group": 1, "ids": ["R2"], "overrides": ["R1"]}]))
    assert run(a, src, rt)["verdict"] == "PASS"


def test_row_meta_must_parse_and_match_the_rows(tmp_path):
    rt = full_rt(tmp_path)
    a, src = gate_args(tmp_path, [ops(tmp_path, "r1.json", "/a/x", 1, 5)])
    meta = tmp_path / "meta.json"
    meta.write_text("[{}, {}]")
    a.row_meta = str(meta)
    assert by(run(a, src, rt))["row-meta"]["verdict"] == "FAIL"
    meta.write_text("[{}]")                                    # one entry, but no group: KeyError in the KEYCLASH check after the fork
    assert "group" in by(run(a, src, rt))["row-meta"]["detail"]
    a.row_meta = str(tmp_path / "absent.json")
    rec = run(a, src, rt)
    assert rec["verdict"] == "FAIL" and by(rec)["inputs"]["verdict"] == "FAIL" and "--row-meta" in by(rec)["inputs"]["detail"]


def test_input_outside_the_declared_roots_is_invisible_in_the_container(tmp_path, monkeypatch):
    monkeypatch.setattr(GPF, "SCRATCH_PREFIX", str(tmp_path))            # lane data lives under the scratch roots; the system is always visible
    rt = full_rt(tmp_path)
    a, src = gate_args(tmp_path, [ops(tmp_path, "r1.json", "/a/x", 1, 5)])
    meta = tmp_path / "elsewhere" / "meta.json"
    meta.parent.mkdir()
    meta.write_text('[{"group": 0, "ids": ["R1"], "overrides": []}]')
    a.row_meta = str(meta)
    rec = run(a, src, rt, roots=[str(src), str(rt), a.out, str(tmp_path / "r1.json")])
    assert by(rec)["inputs"]["verdict"] == "FAIL" and "not visible inside the gate container" in by(rec)["inputs"]["detail"]
    assert by(run(a, src, rt, roots=[str(src), str(rt), a.out, str(tmp_path)]))["inputs"]["verdict"] == "PASS"


def test_script_row_that_needs_the_fork_is_a_warning_not_a_failure(tmp_path):
    rt = full_rt(tmp_path)
    row = tmp_path / "row.py"
    row.write_text("import sys\nopen('physical/needs_the_launch_tree.json')\n")
    a, src = gate_args(tmp_path, [f"script:{row}"])
    rec = run(a, src, rt)
    assert rec["verdict"] == "PASS" and by(rec)["keyclash"]["verdict"] == "WARN"
    assert not (src / "plan_out.json").exists() and sorted(p.name for p in src.iterdir()) == ["ab.json", "plan.json"]   # the source is never written


def test_main_stops_with_rc_2_before_any_fork_and_copies_the_row_meta_into_the_gate_dir(tmp_path, monkeypatch):
    monkeypatch.setenv("OT_STAGE", "2")
    rt = full_rt(tmp_path)
    monkeypatch.delenv("OT_ROW_GATE_PREFLIGHT", raising=False)
    monkeypatch.delenv("OT_ROW_GATE_PREFLIGHT_DONE", raising=False)
    monkeypatch.setattr(RG, "rt_dir", lambda rt_=None: str(rt))
    forked = []
    monkeypatch.setattr(RG, "gate", lambda a: forked.append(1) or 0)
    monkeypatch.setattr(RG.subprocess, "run", lambda *x, **k: forked.append(2) or type("R", (), {"returncode": 0})())
    a, src = gate_args(tmp_path, [])
    meta = tmp_path / "far" / "meta.json"
    meta.parent.mkdir()
    meta.write_text(json.dumps([{"group": 0, "ids": ["R1"], "overrides": []}, {"group": 1, "ids": ["R2"], "overrides": []}]))
    argv = ["gate", "--die", "x", "--src", str(src), "--base", "plan.json", "--asbuilt", "ab.json", "--out", str(tmp_path / "gate"), "--local",
            "--row", ops(tmp_path, "r1.json", "/a/x", 1, 5), "--row", ops(tmp_path, "r2.json", "/a/x", 5, 6), "--row-meta", str(meta)]
    assert RG.main(argv) == 2 and not forked
    rec = json.loads((tmp_path / "gate" / "PREFLIGHT.json").read_text())
    assert rec["verdict"] == "FAIL" and (tmp_path / "gate" / "inputs" / "row_meta.json").is_file()
    meta.write_text(json.dumps([{"group": 0, "ids": ["R1"], "overrides": []}, {"group": 1, "ids": ["R2"], "overrides": ["R1"]}]))
    assert RG.main(argv + ["--preflight-only"]) == 0 and not forked
    assert RG.main(argv) == 0 and forked == [1]                # PASS: the gate itself runs


def test_option_paths_are_declared_inputs_of_the_cached_gate(tmp_path):
    meta = tmp_path / "lane" / "a" / "b" / "c" / "d" / "meta.json"
    meta.parent.mkdir(parents=True)
    meta.write_text("[]")
    ns = type("A", (), {"row": [], "env": [], "row_meta": str(meta), "prior_writes": None, "tap_manifest": None, "native_reset_receipt": None,
                        "die_ctree": None, "resume_fork": None, "g0_baseline": None})()
    assert str(meta.parent) in RG.gate_inputs(ns, {})


def test_fork_reuse_rules(tmp_path):
    key, data = RG.fork_key("/s", "m1", "b", "a", ["r1"])
    key2, data2 = RG.fork_key("/s", "m1", "b", "a", ["r1-fixed"])
    assert data == data2 and key != key2 and RG.fork_key("/s", "m2", "b", "a", ["r1"])[1] != data
    assert RG.fork_reuse(tmp_path, key, data)[1].startswith("unverified")
    RG.fork_state_write(tmp_path, key, data, "fork", failed_step="bind", why="ModuleNotFoundError")
    use, why = RG.fork_reuse(tmp_path, key, data)
    assert use and "bind" in why
    assert RG.fork_reuse(tmp_path, key2, data2) == (False, "rows changed since the fork was used (pass --reuse-fork to keep it)")
    assert RG.fork_reuse(tmp_path, key2, data2, True)[0]
    assert not RG.fork_reuse(tmp_path, "k", "other-data", True)[0]


def test_adopt_fork_moves_a_kept_fork_into_the_new_gate_dir(tmp_path):
    old, new = tmp_path / "g1", tmp_path / "g2"
    (old / "tree").mkdir(parents=True)
    (old / "tree" / "f").write_text("x")
    new.mkdir()
    key, data = RG.fork_key("/s", "m", "b", "a", ["r"])
    msgs = []
    assert not RG.adopt_fork(old, new, key, data, False, msgs.append)        # no state file: never adopted from another dir
    RG.fork_state_write(old, key, data, "fork", failed_step="bind")
    assert RG.adopt_fork(old, new, key, data, False, msgs.append)
    assert (new / "tree" / "f").read_text() == "x" and not (old / "tree").exists() and (new / RG.FORK_STATE).is_file()
    assert RG.fork_reuse(new, key, data)[0]


def test_outputs_and_system_paths_named_by_rows_never_fail(tmp_path):
    rt = full_rt(tmp_path)
    row = tmp_path / "row.py"
    row.write_text("import sys, shutil\nshutil.copyfile(sys.argv[1], sys.argv[2])\n")
    a, src = gate_args(tmp_path, [f"script:{row}::{{in}} {{out}} --dump /nonexistent/dir/out.json --tool /usr/bin/env"],
                       env=["OT_BIND_YOSYS=/usr/bin/env", "X=/no/such/value"])
    rec = run(a, src, rt, roots=[str(src), str(rt), a.out, str(tmp_path)])
    assert by(rec)["inputs"]["verdict"] == "PASS" and rec["verdict"] == "PASS"


def drop_ops(tmp_path, name, path):
    f = tmp_path / name
    f.write_text(json.dumps({"ops": [{"op": "replace", "path": path, "old": {"clk_t16": 1, "clk_t17": 2}, "value": {"clk_t16": 1}}]}))
    return f"ops:{f}"


def test_undeclared_drop_of_an_added_tap_fails_in_the_preflight_and_a_declared_one_passes(tmp_path, monkeypatch):
    monkeypatch.setenv("OT_STAGE", "2")
    """leaf RA200 12-06: a band row's retap dropped added clock taps no row declared; the gate said COMPOSEDROP after a 31 min fork"""
    rt = full_rt(tmp_path)
    row = tmp_path / "retap.py"                               # a script row that silently drops one added tap
    row.write_text("import json, sys\np = json.load(open(sys.argv[1]))\ndel p['partition_types']['t60']['clock']['added_taps']['clk_t17']\n"
                   "json.dump(p, open(sys.argv[2], 'w'))\n")
    a, src = gate_args(tmp_path, [f"script:{row}"])
    (src / "plan.json").write_text(json.dumps({"partition_types": {"t60": {"clock": {"added_taps": {"clk_t16": {"x": 1}, "clk_t17": {"x": 2}}}}}}))

    def go():
        return GPF.run(a, [RG.parse_spec(s) for s in a.row], src, rt, dict(os.environ), RG.apply_rows, KC, drop_check=RG.static_drop_check)
    rec = go()
    c = by(rec)["composedrop"]
    assert rec["verdict"] == "FAIL" and c["verdict"] == "FAIL" and "clk_t17" in c["detail"] and "intended_drops" in c["detail"] and rec["seconds"] < 30
    meta = tmp_path / "meta.json"
    meta.write_text(json.dumps([{"group": 0, "ids": ["BAND"], "overrides": [], "intended_drops": ["partition_types.t60.clock.added_taps.clk_t17 # retap"]}]))
    a.row_meta = str(meta)
    rec = go()
    assert rec["verdict"] == "PASS" and by(rec)["composedrop"]["verdict"] == "PASS" and "1 declared" in by(rec)["composedrop"]["detail"]
    a.row_meta = None
    monkeypatch.setenv("OT_ROW_GATE_PREFLIGHT_DROPS", "warn")
    rec = go()
    assert rec["verdict"] == "PASS" and by(rec)["composedrop"]["verdict"] == "WARN"


def test_preflight_of_a_resumed_gate_applies_the_rows_in_its_kept_fork(tmp_path, monkeypatch):
    rt = full_rt(tmp_path)
    monkeypatch.delenv("OT_ROW_GATE_PREFLIGHT", raising=False)
    monkeypatch.delenv("OT_ROW_GATE_PREFLIGHT_DONE", raising=False)
    monkeypatch.setattr(RG, "rt_dir", lambda rt_=None: str(rt))
    monkeypatch.setattr(RG, "gate", lambda a: 0)
    row = tmp_path / "needs_tree.py"                          # reads the launch tree by relative path: cannot apply without a fork
    row.write_text("import json, sys\nopen('tools/die_plan/marker.txt').read()\np = json.load(open(sys.argv[1]))\np['b'] = 9\njson.dump(p, open(sys.argv[2], 'w'))\n")
    a, src = gate_args(tmp_path, [])
    out = tmp_path / "gate"
    argv = ["gate", "--die", "x", "--src", str(src), "--base", "plan.json", "--asbuilt", "ab.json", "--out", str(out), "--local", "--row", f"script:{row}",
            "--preflight-only"]
    assert RG.main(argv) == 0
    rec = json.loads((out / "PREFLIGHT.json").read_text())
    assert by(rec)["keyclash"]["verdict"] == "WARN" and rec["on_fork"] is False
    (out / "tree").mkdir()                                    # the fork an earlier NOT-READY run left
    (out / "tree" / "plan.json").write_text((src / "plan.json").read_text())
    (out / "launch" / "tools" / "die_plan").mkdir(parents=True)
    (out / "launch" / "tools" / "die_plan" / "marker.txt").write_text("x")
    assert RG.main(argv) == 0
    rec = json.loads((out / "PREFLIGHT.json").read_text())
    assert rec["on_fork"] is True and by(rec)["keyclash"]["verdict"] == "PASS" and by(rec)["composedrop"]["verdict"] == "PASS"


def test_a_heavy_row_is_cut_off_and_reported_as_a_warning(tmp_path):
    rt = full_rt(tmp_path)
    row = tmp_path / "slow.py"
    row.write_text("import time\ntime.sleep(60)\n")
    a, src = gate_args(tmp_path, [f"script:{row}"])
    import time
    t0 = time.time()
    rec = GPF.run(a, [RG.parse_spec(s) for s in a.row], src, rt, dict(os.environ, OT_ROW_GATE_PREFLIGHT_DRY_S="2"), RG.apply_rows, KC)
    assert time.time() - t0 < 20 and rec["verdict"] == "PASS"
    assert by(rec)["keyclash"]["verdict"] == "WARN" and "within 2 s" in by(rec)["keyclash"]["detail"]


def test_frozen_die_plan_row_declares_and_keys_its_autopilot_helpers(tmp_path):
    rt = full_rt(tmp_path)
    frozen = tmp_path / "old" / "tools"
    row = frozen / "die_plan" / "row.py"
    helper = frozen / "autopilot" / "goal_table.py"
    for p in (row, helper):
        p.parent.mkdir(parents=True)
        p.write_text("pass\n")
    a, src = gate_args(tmp_path, [f"script:{row}"], cow=True)
    inputs = RG.gate_inputs(a, {})
    assert str(row.parent) in inputs and str(helper.parent) in inputs

    specs = [RG.parse_spec(a.row[0])]
    old, _ = RG.RZ.row_inputs(specs, src, rt, a.out)
    helper.write_text("VALUE = 3\n")
    new, _ = RG.RZ.row_inputs(specs, src, rt, a.out)
    assert old.keys() == new.keys()
    assert old["row0.autopilot"] != new["row0.autopilot"]
