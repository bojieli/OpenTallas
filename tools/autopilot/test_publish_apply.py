"""LATENCY-R 11-18 (COORD 11-18 optimistic launch): publish_apply apply / bind-fail."""
import argparse
import json
import pytest
import subprocess
import sys
import types
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import publish_apply as PA  # noqa: E402


def coord(tmp_path, die_extra=None):
    c = tmp_path / "coord"
    (c / "autopilot").mkdir(parents=True)
    (c / "lanes/handoff").mkdir(parents=True)
    d = {"src": "/x/old", "event": "E0", "plan_sha256": "s1", "hold_event_items": {"s1": ["cbn_q00", "cbn_q00__cl1", "sle_fe_v1", "slw_st_a_v1"]},
         "owner_lane": "QC-PLAN-R3"}
    d.update(die_extra or {})
    (c / "autopilot/kit_wave.json").write_text(json.dumps({"dies": {"qc": d}}))
    return c


@pytest.mark.parametrize("field", ["hold_record", "hold_records_add"])
def test_advisory_gate_replays_only_exact_installed_hold(field):
    old, tree = "/x/old", "/x/new"
    record = {
        "id": "east", "plan_sha": "s1", "items": ["east"], "route": True,
        "release": [f"tree_ready:qc:{old}"],
    }
    marker = {"die": "qc", "tree": tree, "plan_sha256": "s1", "manifest_hash": "m1"}
    candidate = {"marker": marker, field: record if field == "hold_record" else [record]}
    installed = dict(record, release=[f"tree_ready:qc:{tree}"])
    live = {
        "src": tree, "event": "E1", "plan_sha256": "s1", "src_manifest_hash": "m1",
        "hold_records": [installed],
    }

    replay = PA.advisory_gate_candidate(candidate, live, old, "E1")
    assert not replay.get(field)
    assert candidate[field]
    assert live["hold_records"] == [installed]

    live["hold_records"] = [dict(installed, route=1)]
    assert PA.advisory_gate_candidate(candidate, live, old, "E1")[field] == candidate[field]
    live["hold_records"] = [installed]
    assert PA.advisory_gate_candidate(candidate, live, old, "E2")[field] == candidate[field]


def test_bind_probe_reuses_candidate_contract_without_caching_producer(tmp_path):
    tools = tmp_path / "tools" / "die_plan"
    tools.mkdir(parents=True)
    (tools / "kit_topology.py").write_text("""
def native_contract(raw, asbuilt=None, plan_path=None):
    print("contract", raw["name"])
    return {"types": raw["partition_types"]}

def has_topology(raw, tn, asbuilt=None):
    return True

def bind_matches(raw, tn, out, asbuilt=None, plan_path=None):
    candidate = native_contract(raw, asbuilt, plan_path)
    producer = native_contract({
        "name": "producer", "partition_types": {"same": 1, "changed": 1}
    }, asbuilt, plan_path + ".producer")
    return candidate["types"][tn] == producer["types"][tn]
""")
    plan = tmp_path / "plan.json"
    plan.write_text(json.dumps({"name": "candidate", "partition_types": {"same": 1, "changed": 2}}))
    (tmp_path / "native_topology.json").write_text("{}")
    args = dict(src=str(tmp_path), plan=str(plan), bind_out=str(tmp_path))
    result = subprocess.run([sys.executable, "-I", "-c", PA.PROBE_CAND, json.dumps(args)],
                            check=True, capture_output=True, text=True)
    lines = result.stdout.splitlines()
    assert lines.count("contract candidate") == 1
    assert lines.count("contract producer") == 2
    assert json.loads(lines[-1].removeprefix("AP_JSON ")) == {"checked": 2, "stale": ["changed"], "diff": {}}


def test_types_from_log_matches_whole_plan_item_names():
    items = ["cbn_q00", "cbn_q00__cl1", "sle_fe_v1", "slw_st_a_v1"]
    log = "BIND ERROR cbn_q00__cl1: port mismatch\nLATCHECK FAIL lane 7 in slw_st_a_v1 (u_lane7)\nok sle_fe_v1x"
    assert PA.types_from_log(log, items) == ["cbn_q00__cl1", "slw_st_a_v1"]


def test_bind_fail_record_holds_only_named_types():
    r = PA.bind_fail_record({"plan_sha256": "s1"}, ["a", "b"], "QC-PLAN-R3", "n3-bind", "x")
    assert r["items"] == ["a", "b"] and r["release"] == ["result:QC-PLAN-R3:n3-bind"] and r["cancel_running"] and r["plan_sha"] == "s1"


def test_bind_fail_dry_prints_patch(tmp_path, capsys, monkeypatch):
    c = coord(tmp_path)
    monkeypatch.setattr(PA.HR, "add_record", lambda cfg, die, rec: rec)
    a = types.SimpleNamespace(coord=str(c), die="qc", lane="QC-PLAN-R3", id="n3", types="sle_fe_v1", log=None, reason="", dry=True)
    assert PA.cmd_bind_fail(a) == 0
    patch = json.loads(capsys.readouterr().out)
    assert patch[0]["path"] == "/dies/qc/hold_records" and patch[0]["value"][0]["items"] == ["sle_fe_v1"]


def test_bind_fail_with_no_named_type_holds_nothing(tmp_path):
    c = coord(tmp_path)
    log = tmp_path / "b.log"
    log.write_text("die-wide elab error")
    a = types.SimpleNamespace(coord=str(c), die="qc", lane="L", id="n3", types="", log=str(log), reason="", dry=False)
    assert PA.cmd_bind_fail(a) == 2


def test_apply_is_optimistic_commits_starts_the_advisory_gate_and_posts(tmp_path):
    c = coord(tmp_path)
    cand = tmp_path / "cand.json"
    cand.write_text(json.dumps({"die": "qc", "tree": "/x/new", "manifest_hash": "a" * 64, "plan": "/p", "plan_sha256": "s2", "hosts": ["epyc9"]}))
    seen = {}

    def apply_fn(C, obj, src, ev, pilot_item=None, optimistic=None):
        seen.update(optimistic=optimistic, obj=obj)
        rcpt = Path(C) / "lanes/handoff/qc_atomic_apply_1.json"
        rcpt.write_text("{}")
        return {"applied": "qc", "event": "N3", "source": "/x/new", "receipt": str(rcpt), "warnings": ["ADVISORY publish_gate: none"], "gen_hosts": ["epyc9"]}
    calls = []

    def run(argv, **k):
        calls.append(argv)
        return types.SimpleNamespace(returncode=0, stdout="", stderr="")
    a = types.SimpleNamespace(coord=str(c), candidate=str(cand), allow_no_post_bind='t', expect_source="/x/old", expect_event="E0", lane="QC-PLAN-R3", pilot_item=None, no_gate=False, skip_out_check=True)
    assert PA.cmd_apply(a, run=run, apply_fn=apply_fn, commit_fn=lambda C, r: "ok") == 0
    assert seen["optimistic"] is True and seen["obj"]["optimistic"] is True
    gate = [x for x in calls if x[0] == "systemd-run"][0]
    assert "--expect-source" in gate and gate[gate.index("--expect-source") + 1] == "/x/new" and gate[gate.index("--expect-event") + 1] == "N3"
    gc = json.loads((c / "lanes/handoff/qc_atomic_apply_1.gate_candidate.json").read_text())
    assert gc["optimistic"] is True
    p = [x for x in calls if x[0] == "bash"][0]
    assert p[2] == "QC-PLAN-R3" and "APPLIED-OPTIMISTIC" in p[3] and "advisory warning" in p[3]


def test_apply_starts_background_precheck_on_first_gen_host(tmp_path):
    """PRECHECK-1119: the estimator runs after the apply on the die's first gen host; --no-precheck turns it off"""
    obj = {"die": "qc", "tree": "/x/new", "plan": "physical/p.json", "hosts": ["epyc9"]}
    res = {"applied": "qc", "event": "N3", "gen_hosts": ["epyc8", "epyc9"]}
    pa = PA.precheck_argv(obj, res, "QC-PLAN-R3", now=5)
    assert pa[:11] == ["timeout", "60", "ssh", "-o", "ConnectTimeout=20", "-o", "BatchMode=yes", "-n", "-o", "ControlPath=none", "epyc8"] and "systemd-run" in pa
    assert pa[pa.index("--plan") + 1] == "/x/new/physical/p.json" and pa[pa.index("--tools") + 1] == "/x/new/tools/die_plan"
    assert pa[pa.index("--owner") + 1] == "QC-PLAN-R3" and pa[pa.index("--unit") + 1] == "precheck-qc-5"
    assert pa[pa.index("--kit-hosts") + 1] == ",".join(res.get("gen_hosts") or obj.get("config", {}).get("gen_hosts") or pa[10:11])
    assert PA.precheck_argv({"die": "qc"}, {}, "L") is None
    c = coord(tmp_path)
    cand = tmp_path / "cand.json"
    cand.write_text(json.dumps(dict(obj, manifest_hash="a" * 64, plan_sha256="s2")))

    def apply_fn(C, o, src, ev, pilot_item=None, optimistic=None):
        rcpt = Path(C) / "lanes/handoff/qc_atomic_apply_2.json"
        rcpt.write_text("{}")
        return dict(res, source="/x/new", receipt=str(rcpt), warnings=[])
    for off in (False, True):
        calls = []

        def run(argv, **k):
            calls.append(argv)
            return types.SimpleNamespace(returncode=0, stdout="", stderr="")
        a = types.SimpleNamespace(coord=str(c), candidate=str(cand), allow_no_post_bind='t', expect_source="/x/old", expect_event="E0", lane="QC-PLAN-R3",
                                  pilot_item=None, no_gate=True, no_precheck=off, skip_bind_check=True)
        assert PA.cmd_apply(a, run=run, apply_fn=apply_fn, commit_fn=lambda C, r: "ok") == 0
        assert bool([x for x in calls if x[0] == "timeout" and "precheck_hook.py" in " ".join(x)]) is (not off)
        post = [x for x in calls if x[0] == "bash"][0][3]
        assert ("precheck precheck-qc-" in post) is (not off) and ("precheck off" in post) is off


def test_publish_event_env_preserves_exact_inputs_and_manual_override(tmp_path):
    applied = {"applied": "qc", "event": "C1p-r6", "source": "/scratch/current"}
    cfg = {"event": applied["event"], "src": applied["source"], "tools_sha": "b" * 40,
           "kit_rtl": {"bind_out": "/scratch/current/bind"}, "die_gen_env": {"OT_PGCAP": 1},
           "bind_env": {"OT_HCPARAM_ALL": "ABC"}, "gen_tools_pin": "a" * 40}
    path = PA.write_published_event_env(tmp_path, applied, cfg)
    assert path == tmp_path / "events/C1p-r6.env"
    assert PA.EE.load(str(path)) == {
        "OT_EVENT": "C1p-r6", "OT_EVENT_RT": "a" * 12, "OT_RUN_PREFLIGHT": "fail",
        "OT_EVENT_INPUTS": "/scratch/current,/scratch/current/bind", "OT_PGCAP": "1",
        "OT_HCPARAM_ALL": "ABC",
    }
    path.write_text("OT_EVENT=custom\n")
    assert PA.write_published_event_env(tmp_path, applied, cfg) is None
    assert path.read_text() == "OT_EVENT=custom\n"
    assert PA.write_published_event_env(tmp_path, dict(applied, event="other"), cfg) is None


# S81-DIE-R3 11-18 (COORD): the post-apply strict bind + LATCHECK run in a hardlink copy publish_apply makes, never in the composed tree
import hashlib  # noqa: E402
import os  # noqa: E402
import subprocess  # noqa: E402
import src_manifest as SM  # noqa: E402


PARALLEL_BINDER = "raise RuntimeError('BIND_PARALLEL_REQUIRED: whole-die emit test fixture')\n"


def published_tree(tmp_path, *, binder=PARALLEL_BINDER):
    """a minimal published manifest tree: plan, asbuilt and bind out, read-only (src_manifest.publish's make_ro)"""
    t = tmp_path / "kw45" / "src_x_d8f_work"
    files = {"tools/die_plan/bind.py": binder, "physical/die_plan/s81/plan.json": "{}\n",
             "physical/die_plan/s81/pr/native_bind/asbuilt_run.json": "{}\n", "physical/die_plan/s81/pr/native_bind/out/a.sv": "module a; endmodule\n"}
    for rel, txt in files.items():
        (t / rel).parent.mkdir(parents=True, exist_ok=True)
        (t / rel).write_text(txt)
    m = {"main_sha": "0" * 40, "scope": ["tools", "physical"], "overlay": {},
         "files": {rel: hashlib.sha256(txt.encode()).hexdigest() for rel, txt in files.items()}}
    m["manifest_hash"] = SM.manifest_hash(m)
    (t / SM.MANIFEST).write_text(json.dumps(m))
    (t / SM.HASHFILE).write_text(m["manifest_hash"] + "\n")
    SM.make_ro(str(t))
    return t


def bind_candidate(t, hosts=("epyc8",)):
    nb = f"{t}/physical/die_plan/s81/pr/native_bind"
    return {"die": "s81", "marker": {"tree": str(t), "plan": f"{t}/physical/die_plan/s81/plan.json", "die_gen_env": {"OT_NATIVE_RESET_SCOPE": "die"},
                                     "config": {"gen_hosts": list(hosts), "kit_rtl": {"mode": "bind", "bind_out": f"{nb}/out", "asbuilt": f"{nb}/asbuilt_run.json"}}}}


def _chmod_back(tmp_path):
    for dp, dn, fn in os.walk(tmp_path):
        os.chmod(dp, 0o755)


def test_postbind_spec_is_a_sibling_copy_with_tree_relative_inputs(tmp_path):
    t = tmp_path / "T"
    s = PA.postbind_spec(bind_candidate(t), "1118")
    assert s["copy"] == f"{t}_postbind_1118" and os.path.dirname(s["copy"]) == str(tmp_path)        # a sibling: src_manifest.linked_children sees it
    assert s["plan"] == "physical/die_plan/s81/plan.json" and s["asbuilt"] == "physical/die_plan/s81/pr/native_bind/asbuilt_run.json"
    assert s["host"] == "epyc8" and s["env"] == {"OT_NATIVE_RESET_SCOPE": "die"}
    assert PA.postbind_spec({"tree": "/x", "plan": "/p"}, "1") is None                                    # no bind candidate: nothing to run


def test_postbind_pre_uses_the_candidate_remap_base(tmp_path):
    cand = bind_candidate(tmp_path / "T")
    cand["remap_base"] = "/release/previous plan.json"
    live = {"bind_env": {"OT_PLAN_GATE_BASELINE": "/historical/plan_c.json"}}
    spec = PA.postbind_spec(cand, "1118", live=live)
    assert "export OT_PLAN_GATE_BASELINE='/release/previous plan.json'\n" in PA.postbind_run_sh(spec)

    cand["marker"]["remap_base"] = "/release/reviewed.json"
    spec = PA.postbind_spec(cand, "1118", live=live)
    assert spec["env"]["OT_PLAN_GATE_BASELINE"] == cand["marker"]["remap_base"]


def test_postbind_job_writes_only_under_postbind_never_the_candidate_bind_out(tmp_path):
    s = PA.postbind_spec(bind_candidate(tmp_path / "T"), "1118")
    sh = PA.postbind_run_sh(s)
    assert f"cd {s['copy']}" in sh and "--strict" in sh and "lane_asbuilt_latency.py" in sh
    assert s["bind_out"] not in sh and "native_bind/out" not in sh                                        # the published bind is never rewritten
    assert sh.count(f"--out {s['copy']}/_postbind/out") == 2 and "export OT_NATIVE_RESET_SCOPE=die" in sh


def test_postbind_copy_keeps_the_published_tree_verified_and_unwritten(tmp_path):
    """the D8f failure class: the copy is made by the tool; the published tree still verifies --ro (shared inodes accounted by .link-base) and a
    write in the copy cannot reach it"""
    SM.CACHE_DIR = str(tmp_path / "cache")
    t = published_tree(tmp_path)
    try:
        assert SM.verify(str(t), ro=True, full=True)[0] == []
        s = PA.postbind_spec(bind_candidate(t), "1118")
        p = subprocess.run(["bash", "-c", PA.postbind_prep_sh(s)], capture_output=True, text=True)
        assert p.returncode == 0, p.stderr
        cp = Path(s["copy"])
        assert (cp / "_postbind/run.sh").read_text() == PA.postbind_run_sh(s)
        assert (cp / SM.LINKBASE).read_text().strip() == os.path.realpath(t)
        assert os.lstat(cp / "physical/die_plan/s81/plan.json").st_ino == os.lstat(t / "physical/die_plan/s81/plan.json").st_ino
        errs = SM.verify(str(t), ro=True, full=True)[0]
        assert errs == [], errs                                                                             # still a valid published tree
        with pytest.raises(PermissionError):                                                                # shared files stay read-only
            open(cp / "physical/die_plan/s81/pr/native_bind/out/a.sv", "w")
        (cp / "_postbind/out").mkdir()
        (cp / "_postbind/out/a.sv").write_text("x")                                                         # the job's own outputs are fresh files
        assert (t / "physical/die_plan/s81/pr/native_bind/out/a.sv").read_text() == "module a; endmodule\n"
        again = subprocess.run(["bash", "-c", PA.postbind_prep_sh(s)], capture_output=True, text=True)
        assert again.returncode != 0                                                                        # never over an existing copy
    finally:
        _chmod_back(tmp_path)


def test_postbind_prep_refuses_a_tree_without_manifest(tmp_path):
    t = tmp_path / "W"
    (t / "physical").mkdir(parents=True)
    s = PA.postbind_spec(bind_candidate(t), "1")
    assert subprocess.run(["bash", "-c", PA.postbind_prep_sh(s)], capture_output=True).returncode != 0
    assert not os.path.exists(s["copy"]) and not os.path.exists(s["copy"] + ".part")


@pytest.mark.parametrize("pinned", [False, True])
@pytest.mark.parametrize("parallel", [False, True])
def test_postbind_checks_parallel_capability_before_copy(tmp_path, pinned, parallel):
    # When a pin is declared only the named runtime may qualify the bind.
    old = "print('unqualified historical binder')\n"
    binder = PARALLEL_BINDER if parallel else old
    other_binder = old if parallel else PARALLEL_BINDER
    t = published_tree(tmp_path, binder=other_binder if pinned else binder)
    candidate = bind_candidate(t)
    if pinned:
        pin = "0123456789ab" + "1" * 28
        root = tmp_path / "runtime root"
        entry = root / pin[:12] / "tools/die_plan/bind.py"
        entry.parent.mkdir(parents=True)
        entry.write_text(binder)
        (root / f"{pin[:12]}.manifest.json").write_text(json.dumps({"sha": pin}))
        candidate["marker"]["tools_sha"] = pin
        candidate["marker"]["config"]["tools_rt_root"] = str(root)
    else:
        pin = str(t)
    s = PA.postbind_spec(candidate, "1")
    try:
        p = subprocess.run(["bash", "-c", PA.postbind_prep_sh(s)], capture_output=True, text=True)
        if parallel:
            assert p.returncode == 0, p.stderr
            assert Path(s["copy"], "_postbind/run.sh").is_file()
        else:
            assert p.returncode == 6
            assert "POSTBIND_PARALLEL_REQUIRED" in p.stderr and pin in p.stderr
            assert "parallel-compatible tools pin" in p.stderr
            assert not Path(s["copy"]).exists() and not Path(s["copy"] + ".part").exists()
    finally:
        _chmod_back(tmp_path)


def test_bind_first_parallel_refusal_does_not_try_to_seal(tmp_path):
    t = tmp_path / "published"
    out = tmp_path / "logs"
    calls = []

    def run(argv, **kwargs):
        calls.append(argv)
        (out / "bindfirst-s81-1.log").write_text("POSTBIND_PARALLEL_REQUIRED pin 0123456789ab lacks guard\n")
        return types.SimpleNamespace(returncode=3, stdout="", stderr="")

    dest, txt, fails = PA.bind_first(tmp_path, bind_candidate(t), "L", "s81", run=run, stamp="1", log_dir=out)
    assert not dest and not fails
    assert "POSTBIND_PARALLEL_REQUIRED pin 0123456789ab" in txt
    assert len(calls) == 1


def test_apply_starts_the_post_apply_bind_in_a_copy_and_names_it(tmp_path):
    c = coord(tmp_path)
    t = tmp_path / "T"
    cand = tmp_path / "cand.json"
    cand.write_text(json.dumps(bind_candidate(t)))
    calls = []

    def run(argv, **k):
        calls.append(argv)
        return types.SimpleNamespace(returncode=0, stdout="", stderr="")

    def apply_fn(C, obj, src, ev, pilot_item=None, optimistic=None):
        rcpt = Path(C) / "lanes/handoff/s81_atomic_apply_1.json"
        rcpt.write_text("{}")
        return {"applied": "s81", "event": "D8f", "source": str(t), "receipt": str(rcpt), "warnings": [], "gen_hosts": ["epyc8"]}
    a = types.SimpleNamespace(coord=str(c), candidate=str(cand), allow_no_post_bind='t', expect_source="/x/old", expect_event="E0", lane="S81-DIE-R3", pilot_item=None,
                              no_gate=True, skip_bind_check=True, skip_out_check=True)
    orig = PA.start_postbind
    PA.start_postbind = lambda C, obj, lane, die, run=None: orig(C, obj, lane, die, run=run, stamp="1118", log_dir=str(tmp_path / "pb"))
    try:
        assert PA.cmd_apply(a, run=run, apply_fn=apply_fn, commit_fn=lambda C, r: "ok") == 0
    finally:
        PA.start_postbind = orig
    unit = [x for x in calls if x[0] == "systemd-run"][0]
    assert unit[unit.index("--unit") + 1] == "postbind-s81-1118"
    body = unit[-1]
    assert f"--plan-job bind --dir {t}_postbind_1118" in body and f"{t}_postbind_1118/_postbind/run.sh" in body and "POST-APPLY-BIND" in body
    assert (tmp_path / "pb/postbind-s81-1118.prep.sh").read_text() == PA.postbind_prep_sh(PA.postbind_spec(bind_candidate(t), "1118"))
    p = [x for x in calls if x[0] == "bash"][0]
    assert "postbind-s81-1118" in p[3] and f"{t}_postbind_1118" in p[3]
    calls.clear()
    a.no_post_bind = True
    assert PA.cmd_apply(a, run=run, apply_fn=apply_fn, commit_fn=lambda C, r: "ok") == 0
    started = [x[x.index("--unit") + 1] for x in calls if x[0] == "systemd-run"]             # only the report-only full-die check
    assert len(started) == 1 and started[0].startswith("pubgate-")


def test_postbind_unit_prep_line_really_makes_the_copy(tmp_path):
    """D8f 11-19: the unit's own prep line (not the script alone) must deliver the script over ssh stdin and make the copy; a fake ssh that
    honours -n (stdin = /dev/null) runs the host side locally"""
    SM.CACHE_DIR = str(tmp_path / "cache")
    t = published_tree(tmp_path)
    fake = tmp_path / "bin"
    fake.mkdir()
    (fake / "ssh").write_text('#!/bin/bash\nn=0; for x in "$@"; do [ "$x" = -n ] && n=1; done\n'
                              '[ $n = 1 ] && exec bash -s < /dev/null\nexec bash -s\n')
    (fake / "ssh").chmod(0o755)
    calls = []

    def run(argv, **k):
        calls.append(argv)
        return types.SimpleNamespace(returncode=0, stdout="", stderr="")
    try:
        unit, txt = PA.start_postbind(str(tmp_path / "coord"), bind_candidate(t), "S81-DIE-R3", "s81", run=run, stamp="1119", log_dir=str(tmp_path / "pb"))
        assert unit == "postbind-s81-1119"
        body = calls[0][-1]
        prep_line = body.split("\n")[0].replace(" || ", " && echo PREP_OK || echo PREP_FAIL #", 1)
        p = subprocess.run(["bash", "-c", prep_line], capture_output=True, text=True, env=dict(os.environ, PATH=f"{fake}:{os.environ['PATH']}"))
        assert "PREP_OK" in p.stdout, (p.stdout, p.stderr, (tmp_path / "pb/postbind-s81-1119.log").read_text())
        assert (Path(f"{t}_postbind_1119") / "_postbind/run.sh").is_file()
        assert SM.verify(str(t), ro=True, full=True)[0] == []
    finally:
        _chmod_back(tmp_path)


# ---- adopt-bind (COORD 11-19): a green post-bind switches kit_rtl.bind_out ---------------------------------------------------
class _R:
    def __init__(self, rc=0, out="", err=""):
        self.returncode, self.stdout, self.stderr = rc, out, err


def _adopt_cfg(tmp_path, old="/t/tree_bind_old"):
    C = tmp_path / "coord"
    (C / "autopilot").mkdir(parents=True)
    (C / "bin").mkdir()
    (C / "bin/post.sh").write_text("#!/bin/bash\n")
    cfg = {"dies": {"s81": {"src": "/t/tree", "plan": "/t/tree/plan.json", "gen_hosts": ["epyc8", "epyc10", "intel1"], "gen_host": "epyc8",
                            "kit_rtl": {"mode": "bind", "bind_out": old, "asbuilt": "/t/tree/asbuilt.json"},
                            "item_inputs": {"a": {"kit_rtl": {"bind_out": old}}, "b": {"kit_rtl": {"bind_out": "/other"}}, "c/d": {"kit_rtl": {"bind_out": old}}}}}}
    (C / "autopilot/kit_wave.json").write_text(json.dumps(cfg))
    return C, cfg


def test_adopt_bind_plan_repoints_the_die_and_the_items_that_named_the_old_bind(tmp_path):
    C, cfg = _adopt_cfg(tmp_path)
    p = PA.adopt_bind_plan(cfg, "s81", "/t/tree", "/t/tree_postbind_0101", "0101", "epyc8")
    assert p["dest"] == "/t/tree_bind_0101" and p["out"] == "/t/tree_postbind_0101/_postbind/out" and p["hosts"] == ["epyc10", "intel1"]
    paths = [o["path"] for o in p["patch"]]
    assert paths == ["/dies/s81/kit_rtl/bind_out", "/dies/s81/item_inputs/a/kit_rtl/bind_out", "/dies/s81/item_inputs/c~1d/kit_rtl/bind_out"]
    assert all(o["value"] == "/t/tree_bind_0101" for o in p["patch"])
    assert PA.adopt_bind_plan({"dies": {"s81": {"kit_rtl": {"mode": "native"}}}}, "s81", "/t", "/c", "1", "h") is None


def test_adopt_bind_green_seals_replicates_checks_and_switches_once(tmp_path):
    C, cfg = _adopt_cfg(tmp_path)
    calls = []
    def run(argv, **k):
        calls.append(argv)
        if argv[0] == "ssh" and "bash -s" in argv[-1]:
            return _R(0, "ADOPT_SEAL /t/tree_bind_0101\n")
        return _R(0)
    a = argparse.Namespace(die="s81", lane="S81-DIE-R3", tree="/t/tree", copy="/t/tree_postbind_0101", host="epyc8", id="u1", stamp="0101", coord=str(C))
    rc = PA.cmd_adopt_bind(a, run=run, check_fn=lambda obj, run=None: (True, "bind matches the candidate on 40/40 types (epyc8)"))
    assert rc == 0
    rsyncs = [c for c in calls if c[0] == "ssh" and "rsync" in c[-1]]
    assert [c[-1].split()[-1].split(":")[0] for c in rsyncs] == ["epyc10", "intel1"]
    edits = [c for c in calls if any("kit_wave_edit.py" in str(x) for x in c)]
    assert len(edits) == 1 and "--patch-file" in edits[0]


def test_adopt_bind_mismatch_switches_nothing_and_bind_fails_only_the_named_types(tmp_path):
    C, cfg = _adopt_cfg(tmp_path)
    calls = []
    def run(argv, **k):
        calls.append(argv)
        return _R(0, "ADOPT_SEAL x\n") if (argv[0] == "ssh" and "bash -s" in argv[-1]) else _R(0)
    a = argparse.Namespace(die="s81", lane="S81-DIE-R3", tree="/t/tree", copy="/t/c", host="epyc8", id="u1", stamp="0101", coord=str(C))
    txt = "bind /t/x does not match the candidate on 2/40 types (epyc8): differs {}; e.g. svc_a, ot_leaf__t3.  A clock_table_sha256-only difference = ..."
    rc = PA.cmd_adopt_bind(a, run=run, check_fn=lambda obj, run=None: (False, txt))
    assert rc == 1
    assert not any(any("kit_wave_edit.py" in str(x) for x in c) for c in calls)
    bf = [c for c in calls if "bind-fail" in c]
    assert len(bf) == 1 and bf[0][bf[0].index("--types") + 1] == "svc_a,ot_leaf__t3"


def test_adopt_bind_stops_when_the_seal_or_a_replica_fails(tmp_path):
    C, cfg = _adopt_cfg(tmp_path)
    a = argparse.Namespace(die="s81", lane="L", tree="/t/tree", copy="/t/c", host="epyc8", id="u", stamp="1", coord=str(C))
    assert PA.cmd_adopt_bind(a, run=lambda argv, **k: _R(1, "", "no such dir"), check_fn=lambda *x, **y: (True, "")) == 2
    def run2(argv, **k):
        if argv[0] == "ssh" and "bash -s" in argv[-1]:
            return _R(0, "ADOPT_SEAL x\n")
        return _R(23, "", "rsync boom") if "rsync" in argv[-1] else _R(0)
    calls = []
    assert PA.cmd_adopt_bind(a, run=run2, check_fn=lambda *x, **y: calls.append(1) or (True, "")) == 2 and not calls


def test_post_bind_unit_runs_adopt_only_after_a_pass():
    obj = {"marker": {"tree": "/t/tree", "plan": "/t/tree/plan.json", "config": {"kit_rtl": {"mode": "bind", "bind_out": "/b", "asbuilt": "a.json"}, "gen_hosts": ["epyc8"]}}}
    seen = []
    PA.start_postbind("/c", obj, "L", "s81", run=lambda argv, **k: seen.append(argv) or _R(0), stamp="0101", log_dir="/tmp/pb_t")
    body = seen[0][-1]
    assert "[ $rc = 0 ] && python3 -I" in body and "adopt-bind --die s81" in body
    seen.clear()
    PA.start_postbind("/c", obj, "L", "s81", run=lambda argv, **k: seen.append(argv) or _R(0), stamp="0102", log_dir="/tmp/pb_t", auto_adopt=False)
    assert "adopt-bind" not in seen[0][-1]


# ---- bind-first (COORD 11-19, FABLE-FLOW-0358 A): the strict bind runs on the new tree BEFORE the apply; tree + bind switch in one commit -------------------
def _bf_setup(tmp_path):
    c = coord(tmp_path)
    cand = tmp_path / "cand_bf.json"
    cand.write_text(json.dumps({"die": "s81", "marker": {"tree": "/x/new", "plan": "/x/new/p.json", "config": {"kit_rtl": {"mode": "bind", "bind_out": "/x/oldbind", "asbuilt": "/x/new/a.json"},
                                                                                                         "gen_hosts": ["epyc8", "epyc10"]}}}))
    seen = {}

    def apply_fn(C, o, src, ev, pilot_item=None, optimistic=None):
        seen["obj"] = o
        rcpt = Path(C) / "lanes/handoff/s81_atomic_apply_1.json"
        rcpt.write_text("{}")
        return {"applied": "s81", "event": "E2", "source": "/x/new", "receipt": str(rcpt), "warnings": [], "gen_hosts": ["epyc8"]}
    return c, cand, seen, apply_fn


def test_bind_first_switches_tree_with_the_new_bind_and_bind_fails_only_the_stale_types(tmp_path):
    c, cand, seen, apply_fn = _bf_setup(tmp_path)
    calls, order = [], []
    a = types.SimpleNamespace(coord=str(c), candidate=str(cand), allow_no_post_bind='t', expect_source="/x/old", expect_event="E0", lane="S81-DIE-R3", pilot_item=None, no_gate=True, no_precheck=True, skip_out_check=True)
    checks = iter([(False, "bind /x/oldbind does not match", ["t1", "t2"]), (False, "new bind: 1 type differs", ["t7"])])
    a.bind_check_fn = lambda o, run=None: next(checks)
    a.bind_first_fn = lambda C, o, lane, die, run=None, **k: (order.append("bind") or ("/x/new_bind_0101", "bind-first ok", []))

    def apply_fn2(C, o, src, ev, pilot_item=None, optimistic=None):
        order.append("apply")
        return apply_fn(C, o, src, ev, pilot_item, optimistic)

    def run(argv, **k):
        calls.append(argv)
        return types.SimpleNamespace(returncode=0, stdout="", stderr="")
    assert PA.cmd_apply(a, run=run, apply_fn=apply_fn2, commit_fn=lambda C, r: "ok") == 0
    assert order == ["bind", "apply"]                                                                   # the bind first, the tree switch after it
    m = seen["obj"]["marker"]
    assert m["config"]["kit_rtl"]["bind_out"] == "/x/new_bind_0101" and m["bind_out"] == "/x/new_bind_0101"     # one candidate: tree and bind in the same commit
    bf = [x for x in calls if "bind-fail" in x]
    assert len(bf) == 1 and bf[0][bf[0].index("--types") + 1] == "t7"                                   # ONLY the types the NEW bind still mismatches
    assert a.no_post_bind is True                                                                       # nothing left for the post-bind to do


def test_bind_first_without_bind_output_refuses_and_leaves_the_old_tree(tmp_path):
    c, cand, seen, apply_fn = _bf_setup(tmp_path)
    a = types.SimpleNamespace(coord=str(c), candidate=str(cand), allow_no_post_bind='t', expect_source="/x/old", expect_event="E0", lane="L", pilot_item=None, no_gate=True, no_precheck=True, skip_out_check=True)
    a.bind_check_fn = lambda o, run=None: (False, "stale", ["t1"])
    a.bind_first_fn = lambda C, o, lane, die, run=None, **k: ("", "bind-first: no bind output", ["svc_a"])
    assert PA.cmd_apply(a, run=lambda *x, **k: types.SimpleNamespace(returncode=0, stdout="", stderr=""), apply_fn=apply_fn, commit_fn=lambda C, r: "ok") == 4
    assert "obj" not in seen                                                                           # apply_marker never ran


def test_no_bind_first_keeps_the_old_refusal_and_a_matching_bind_applies_directly(tmp_path):
    c, cand, seen, apply_fn = _bf_setup(tmp_path)
    run = lambda *x, **k: types.SimpleNamespace(returncode=0, stdout="", stderr="")
    a = types.SimpleNamespace(coord=str(c), candidate=str(cand), allow_no_post_bind='t', expect_source="/x/old", expect_event="E0", lane="L", pilot_item=None, no_gate=True, no_precheck=True, no_bind_first=True, skip_out_check=True)
    a.bind_check_fn = lambda o, run=None: (False, "stale", ["t1"])
    assert PA.cmd_apply(a, run=run, apply_fn=apply_fn, commit_fn=lambda C, r: "ok") == 4
    b = types.SimpleNamespace(coord=str(c), candidate=str(cand), allow_no_post_bind='t', expect_source="/x/old", expect_event="E0", lane="L", pilot_item=None, no_gate=True, no_precheck=True, skip_out_check=True)
    b.bind_check_fn = lambda o, run=None: (True, "matches", [])
    b.bind_first_fn = lambda *x, **k: (_ for _ in ()).throw(AssertionError("bind-first must not run when the bind matches"))
    assert PA.cmd_apply(b, run=run, apply_fn=apply_fn, commit_fn=lambda C, r: "ok") == 0


def test_bind_first_seals_and_replicates_the_output_before_returning(tmp_path):
    c = coord(tmp_path)
    obj = {"die": "s81", "marker": {"tree": "/x/new", "plan": "/x/new/p.json", "config": {"kit_rtl": {"mode": "bind", "bind_out": "/b", "asbuilt": "a.json"}, "gen_hosts": ["epyc8", "epyc10"]}}}
    (c / "autopilot/kit_wave.json").write_text(json.dumps({"dies": {"s81": {"plan": "/x/new/p.json"}}}))
    calls = []

    def run(argv, **k):
        calls.append(argv)
        out = "ADOPT_SEAL /x/new_bind_0101\n" if (argv[0] == "ssh" and argv[-1] == "bash -s") else ""
        return types.SimpleNamespace(returncode=0, stdout=out, stderr="")
    dest, txt, fails = PA.bind_first(c, obj, "L", "s81", run=run, host="epyc8", stamp="0101", log_dir=str(tmp_path / "ld"))
    assert dest == "/x/new_bind_0101"
    assert calls[0][:2] == ["bash", "-c"] and "plan-job bind" in calls[0][2] and "POSTBIND_COPY" in calls[0][2]
    assert any("rsync" in x[-1] and "epyc10:/x/new_bind_0101/" in x[-1] for x in calls if x[0] == "ssh")


def test_bind_env_passes_the_die_bind_env_and_bind_first_has_no_fixed_wall_cap(tmp_path):
    """COORD 11-19 KV: the strict bind gets the die's OT_* (live die_gen_env + bind_env, marker wins); no 4 h cap, a no-progress watch instead"""
    t = tmp_path / "T"
    cand = bind_candidate(t)
    live = {"die_gen_env": {"OT_KV_HEAD_KST": "2", "OT_X": "live", "NOT_OT": "1"}, "bind_env": {"OT_HCPARAM_ALL": "1"}}
    m = cand.get("marker", cand)
    m.setdefault("die_gen_env", {})["OT_X"] = "plan"
    s = PA.postbind_spec(cand, "1118", live=live)
    assert s["env"]["OT_KV_HEAD_KST"] == "2" and s["env"]["OT_HCPARAM_ALL"] == "1" and s["env"]["OT_X"] == "plan" and "NOT_OT" not in s["env"]
    assert s["env"]["OT_NATIVE_RESET_SCOPE"] == "die"
    sh = PA.postbind_run_sh(s)
    assert "export OT_HCPARAM_ALL=1" in sh and "export OT_KV_HEAD_KST=2" in sh
    seen = {}
    (tmp_path / "autopilot").mkdir()
    (tmp_path / "autopilot/kit_wave.json").write_text(json.dumps({"dies": {"s81": {}}}))

    def fake(argv, **k):
        if not seen:
            seen.update(k, body=argv[-1])
        return types.SimpleNamespace(returncode=0, stdout="", stderr="")
    PA.bind_first(tmp_path, cand, "L", "s81", run=fake, host="epyc8", stamp="1", log_dir=tmp_path / "ld")
    assert seen["timeout"] is None and "BIND-NO-PROGRESS" in seen["body"] and 'kill "$pid"' in seen["body"]


@pytest.mark.parametrize("cpu_advances", [False, True])
def test_bind_first_observes_remote_scope_and_still_stops_stalled_launch(tmp_path, monkeypatch, cpu_advances):
    import os
    import subprocess

    ssh = tmp_path / "ssh"
    ssh.write_text("""#!/bin/bash
[[ "$*" == *epyc8*oth-ubuntu-231-12345* ]] || exit 4
count=$(cat "$TICKS" 2>/dev/null || echo 0)
count=$(( count + 1 ))
echo "$count" > "$TICKS"
if [[ "$ADVANCE" == yes ]]; then
    printf '33:50 %s\n' "$count"
    if [[ "$count" -ge 4 ]]; then
        printf 'done\n' > "$RELEASE"
    fi
else
    printf '33:50 1\n'
fi
""")
    ssh.chmod(0o755)
    log = tmp_path / "client log"
    log.write_text("ot-heavy: admitted on key-cardinal as oth-ubuntu-231-12345 after 0 s\n")
    release = tmp_path / "release"
    os.mkfifo(release)
    env = dict(os.environ, RELEASE=str(release), PATH=f"{tmp_path}:{os.environ['PATH']}", TICKS=str(tmp_path / "ticks"),
               CLOCK=str(tmp_path / "clock"), ADVANCE="yes" if cpu_advances else "no")
    monkeypatch.setattr(PA, "BIND_NO_PROGRESS_S", 120)
    poll = PA.postbind_wait_sh({"copy": "/other host/design", "host": "epyc8"}, log)
    bash = """date() {
        t=$(cat "$CLOCK" 2>/dev/null || echo 0)
        t=$(( t + 61 ))
        echo "$t" > "$CLOCK"
        echo "$t"
    }
    sleep() { /bin/sleep 0.05; }
    # Keep the launcher alive until SSH observes progress or the watchdog stops it.
    exec 8<>"$RELEASE"
    read -r -t 30 line <&8 &
    """ + poll
    result = subprocess.run(["bash", "-c", bash], capture_output=True, text=True, env=env, timeout=35)
    assert (tmp_path / "ticks").is_file(), (result.stderr, poll)
    if cpu_advances:
        assert result.returncode == 0, result.stderr
        assert int((tmp_path / "ticks").read_text()) >= 4
        assert "BIND-NO-PROGRESS" not in log.read_text()
    else:
        assert result.returncode != 0
        assert "BIND-NO-PROGRESS" in log.read_text()


def _local_ssh(calls=None):
    """run the ssh'd probe command on this machine (the last argv element is the remote command)"""
    import subprocess

    def run(argv, **k):
        if calls is not None:
            calls.append(argv)
        r = subprocess.run(["bash", "-c", argv[-1]], capture_output=True, text=True, timeout=120)
        return types.SimpleNamespace(returncode=r.returncode, stdout=r.stdout, stderr=r.stderr)
    return run


def _bind_dirs(tmp_path, stale=True):
    import os
    t = tmp_path / "T"; sealed = tmp_path / "sealed_bind"
    out = t / "physical/die_plan/s81/plan_of_record/native_bind/out"
    for d, tag in ((sealed, "SEALED"), (out, "STALE")):
        (d / "rtl").mkdir(parents=True)
        for m in ("m1", "m2", "m3"):
            (d / "rtl" / f"{m}.sv").write_text(f"module {m}; // {tag if (d == out and m != 'm3' and stale) else 'SEALED'}\nendmodule\n")
        (d / "bind_report.json").write_text('{"tag": "%s"}' % ("OLD" if d == out and stale else "SEALED"))
    for p in (out / "rtl", out):
        os.chmod(p, 0o555)                                   # the base copy is sealed read-only, as publish leaves it
    return t, sealed, out


def test_out_sync_verifies_selected_bind_without_rewriting_published_out(tmp_path):
    t, sealed, out = _bind_dirs(tmp_path)
    before = {p.relative_to(out): p.read_bytes() for p in out.rglob("*") if p.is_file()}
    obj = bind_candidate(t)
    marker = obj["marker"]
    marker.update(die="s81", bind_out=str(out), asbuilt="legacy.json")
    marker["config"]["kit_rtl"].update(bind_out=str(sealed), asbuilt="selected.json")
    selected = PA.A.marker_kit_rtl(marker)
    assert selected["bind_out"] == str(sealed) and selected["asbuilt"] == "selected.json"
    assert PA.candidate_bind_args(obj)[0]["bind_out"] == str(sealed)
    ok, lines = PA.out_sync(obj, run=_local_ssh())
    _chmod_back(tmp_path)
    assert ok is True and "selected bind verified" in lines[0], lines
    assert before == {p.relative_to(out): p.read_bytes() for p in out.rglob("*") if p.is_file()}



def test_out_sync_refuses_when_the_sealed_bind_is_missing_or_a_host_does_not_answer(tmp_path):
    t, sealed, out = _bind_dirs(tmp_path)
    obj = {"die": "s81", "marker": {"die": "s81", "tree": str(t), "plan": str(t / "p.json"), "config": {"gen_hosts": ["h1"], "kit_rtl": {"mode": "bind", "bind_out": str(tmp_path / "gone"), "asbuilt": ""}}}}
    ok, lines = PA.out_sync(obj, run=_local_ssh())
    _chmod_back(tmp_path)
    assert ok is False and "bind has no RTL modules" in lines[0]
    obj["marker"]["config"]["kit_rtl"]["bind_out"] = str(sealed)
    ok, lines = PA.out_sync(obj, run=lambda argv, **k: types.SimpleNamespace(returncode=255, stdout="", stderr="ssh: down"))
    assert ok is False and "no answer" in lines[0]
    obj["marker"]["tree"] = str(tmp_path / "no_tree_here")
    ok, lines = PA.out_sync(obj, run=_local_ssh())
    assert ok is True and "no tree here" in lines[0]                         # a host without the tree is skipped, not a failure


def test_a_kit_that_reads_the_trees_own_out_is_verified(tmp_path):
    t, _, out = _bind_dirs(tmp_path)
    obj = {"die": "s81", "marker": {"die": "s81", "tree": str(t), "plan": "p", "config": {"gen_hosts": ["h1"], "kit_rtl": {"mode": "bind", "bind_out": str(out)}}}}
    ok, lines = PA.out_sync(obj, run=_local_ssh())
    _chmod_back(tmp_path)
    assert ok is True and "selected bind verified" in lines[0]
    assert PA.out_sync({"die": "s81", "marker": {"tree": str(t), "config": {"kit_rtl": {"mode": "off"}}}})[0] is None


def test_apply_refuses_the_event_commit_when_the_out_cannot_be_synced(tmp_path, capsys):
    c = coord(tmp_path)
    t = tmp_path / "T"
    cand = tmp_path / "cand.json"
    cand.write_text(json.dumps(bind_candidate(t)))
    committed = []
    a = types.SimpleNamespace(coord=str(c), candidate=str(cand), allow_no_post_bind='t', expect_source="/x/old", expect_event="E0", lane="S81-DIE-R3", pilot_item=None, no_gate=True, no_precheck=True,
                              skip_bind_check=True, out_sync_fn=lambda o, run=None: (False, ["epyc8: differs sealed=397 out=397 differing files=343"]))
    rc = PA.cmd_apply(a, run=_local_ssh(), apply_fn=lambda *x, **k: committed.append("apply") or {}, commit_fn=lambda *x: committed.append("commit"))
    out = capsys.readouterr().out
    assert rc == 5 and committed == [] and "OUT-SYNC epyc8: differs" in out and "APPLY REFUSED" in out


def test_apply_checks_bind_digests_on_the_final_retained_hosts(tmp_path, monkeypatch):
    c = coord(tmp_path)
    candidate = tmp_path / "candidate.json"
    candidate.write_text(json.dumps(bind_candidate(tmp_path / "tree")))
    calls = []

    def out_sync(obj, run=None, hosts=None):
        calls.append(hosts)
        if hosts:
            return False, ["epyc7: selected bind digest differs"]
        return True, ["epyc9: selected bind verified"]

    def apply_marker(*args, verify_retained_bind, **kwargs):
        verify_retained_bind(["epyc9", "epyc7"])
        raise AssertionError("bind divergence allowed the apply to proceed")

    monkeypatch.setattr(PA, "out_sync", out_sync)
    monkeypatch.setattr(PA.A, "apply_marker", apply_marker)
    args = types.SimpleNamespace(coord=str(c), candidate=str(candidate), expect_source="/x/old", expect_event="E0",
                                 pilot_item=None, skip_bind_check=True)
    assert PA.cmd_apply(args, commit_fn=lambda *x: pytest.fail("event committed with divergent bind")) == 5
    assert calls == [None, ["epyc9", "epyc7"]]


def test_apply_refuses_without_a_post_apply_bind_candidate(tmp_path):
    """POSTBIND-FAILCLOSED 11-23: a script-mode candidate (post_bind null, HEAD s2) and --no-post-bind are refused before the switch (rc 6)"""
    c = tmp_path / "coord"; (c / "autopilot").mkdir(parents=True); (c / "lanes/handoff").mkdir(parents=True)
    cand = tmp_path / "cand.json"
    cand.write_text(json.dumps({"die": "qc", "tree": "/t", "config": {"kit_rtl": {"mode": "script", "script": "/t/k.sh"}}}))
    called = []
    a = types.SimpleNamespace(coord=str(c), candidate=str(cand), expect_source="/x/old", expect_event="E0", lane="L", pilot_item=None, no_gate=True,
                              no_precheck=True, skip_out_check=True, skip_bind_check=True)
    rc = PA.cmd_apply(a, run=lambda *x, **k: types.SimpleNamespace(returncode=0, stdout="", stderr=""), apply_fn=lambda *x, **k: called.append(1), commit_fn=lambda C, r: "ok")
    assert rc == 6 and not called
    cand.write_text(json.dumps({"die": "qc", "tree": "/t", "config": {"kit_rtl": {"mode": "bind", "bind_out": "/b"}}}))
    a.no_post_bind = True
    assert PA.cmd_apply(a, run=lambda *x, **k: types.SimpleNamespace(returncode=0, stdout="", stderr=""), apply_fn=lambda *x, **k: called.append(1), commit_fn=lambda C, r: "ok") == 6
    assert not called


def test_postbind_required_problem_and_post_bind_that_does_not_start_is_rc6(tmp_path):
    assert PA.postbind_required_problem({"config": {"kit_rtl": {"mode": "bind", "bind_out": "/b"}}}) == ""
    assert "not bind mode" in PA.postbind_required_problem({"config": {"kit_rtl": {"mode": "script"}}})
    c = tmp_path / "coord"; (c / "autopilot").mkdir(parents=True); (c / "lanes/handoff").mkdir(parents=True)
    cand = tmp_path / "cand.json"
    cand.write_text(json.dumps({"die": "qc", "tree": "/t", "config": {"kit_rtl": {"mode": "bind", "bind_out": "/b"}}}))
    posts = []
    a = types.SimpleNamespace(coord=str(c), candidate=str(cand), expect_source="/x/old", expect_event="E0", lane="L", pilot_item=None, no_gate=True,
                              no_precheck=True, skip_out_check=True, skip_bind_check=True, postbind_fn=lambda *x, **k: (None, "ssh failed"))
    def run(argv, **k):
        posts.append(argv); return types.SimpleNamespace(returncode=0, stdout="", stderr="")
    rc = PA.cmd_apply(a, run=run, apply_fn=lambda *x, **k: {"applied": "qc", "receipt": str(tmp_path / "r.json"), "event": "E1"}, commit_fn=lambda C, r: "ok")
    assert rc == 6 and any("POSTBIND-MISSING" in " ".join(map(str, p)) for p in posts)


def test_postbind_runs_named_tools_against_the_copied_design(tmp_path):
    import shutil

    root = tmp_path / "runtime root"
    tree = tmp_path / "published tree"
    pin = "0123456789ab" + "1" * 28
    runtime = root / pin[:12]
    tools = runtime / "tools/die_plan"
    tools.mkdir(parents=True)
    composer = runtime / "tools/autopilot/rt_launch_tree.sh"
    composer.parent.mkdir()
    shutil.copyfile(HERE / composer.name, composer)
    (tools / "schema.py").write_text("schema from the pinned runtime\n")
    manifest = root / f"{pin[:12]}.manifest.json"
    manifest.write_text(json.dumps({"sha": pin}))
    cand = bind_candidate(tree)
    cand["marker"]["tools_sha"] = pin
    cand["marker"]["config"].update(tools_from_rt=True, tools_rt_root=str(root))
    s = PA.postbind_spec(cand, "1118", live={"tools_sha": "f" * 40})
    copy = Path(s["copy"])
    (copy / s["plan"]).parent.mkdir(parents=True)
    (copy / s["plan"]).write_text("plan from the published source\n")
    stale_tools = copy / "tools/die_plan"
    stale_tools.mkdir(parents=True)
    (stale_tools / "schema.py").write_text("schema from the frozen design\n")
    launch = copy / "_postbind/launch"
    checks = (
        "import os\n"
        "from pathlib import Path\n"
        f"root = Path(os.environ['OT_REPO_ROOT'])\n"
        f"assert root == Path({str(launch)!r})\n"
        "assert (root / 'tools/die_plan/schema.py').read_text() == 'schema from the pinned runtime\\n'\n"
        f"assert (root / {s['plan']!r}).read_text() == 'plan from the published source\\n'\n"
        f"assert os.environ['OT_PLAN_ROOT'] == {str((copy / s['plan']).parent)!r}\n"
        f"assert os.environ['OT_RT_CURRENT'] == {str(runtime)!r}\n"
    )
    (tools / "bind.py").write_text(checks + "import sys\nassert sys.argv[1] in ('elab', 'bind')\n")
    (tools / "lane_asbuilt_latency.py").write_text(checks)
    sh = PA.postbind_run_sh(s)
    good = subprocess.run(["bash", "-c", sh], capture_output=True, text=True)
    assert good.returncode == 0, (good.stdout, good.stderr)
    assert f"POSTBIND_RUNTIME {pin} {runtime}" in good.stdout
    assert "POSTBIND_DONE elab 0 bind 0 latcheck 0" in good.stdout
    assert (stale_tools / "schema.py").read_text() == "schema from the frozen design\n"

    manifest.write_text(json.dumps({"sha": pin[:12] + "2" * 28}))
    bad = subprocess.run(["bash", "-c", sh], capture_output=True, text=True)
    assert bad.returncode == 6 and "POSTBIND_RUNTIME unavailable" in bad.stderr
    assert "ELAB_RC" not in bad.stdout

    cand["marker"]["config"]["tools_from_rt"] = False
    assert "POSTBIND_RUNTIME" not in PA.postbind_run_sh(PA.postbind_spec(cand, "1118"))


def test_postbind_spec_forwards_rows_proofs(tmp_path):
    t = tmp_path / "T"
    cand = bind_candidate(t)
    cand["marker"]["rows_proofs"] = [f"{t}/physical/die_plan/qwen_compute/plan_of_record/rows_proofs/p.json", "rel/q.json"]
    s = PA.postbind_spec(cand, "1")
    assert s["env"]["OT_PRE_ROWS_PROOFS"] == os.pathsep.join(["physical/die_plan/qwen_compute/plan_of_record/rows_proofs/p.json", "rel/q.json"])
    assert "export OT_PRE_ROWS_PROOFS=" in PA.postbind_run_sh(s)
    assert "OT_PRE_ROWS_PROOFS" not in PA.postbind_spec(bind_candidate(t), "1")["env"]


def test_postbind_parallel_refusal_names_current_parallel_pin(tmp_path):
    old = "print('unqualified historical binder')\n"
    t = published_tree(tmp_path, binder=old)
    root = tmp_path / "rt"
    cur = root / "aaaaaaaaaaaa" / "tools/die_plan"
    cur.mkdir(parents=True)
    (cur / "bind.py").write_text(PARALLEL_BINDER)
    (root / "current").symlink_to("aaaaaaaaaaaa")
    cand = bind_candidate(t)
    cand["marker"]["config"]["tools_rt_root"] = str(root)
    s = PA.postbind_spec(cand, "1")
    try:
        p = subprocess.run(["bash", "-c", PA.postbind_prep_sh(s)], capture_output=True, text=True)
        assert p.returncode == 6 and "POSTBIND_PARALLEL_REQUIRED" in p.stderr
        assert "Current parallel-capable pin: aaaaaaaaaaaa" in p.stderr and "not selected automatically" in p.stderr
        assert not Path(s["copy"]).exists()
        (cur / "bind.py").write_text(old)                      # current is not parallel-capable either: no hint
        p = subprocess.run(["bash", "-c", PA.postbind_prep_sh(s)], capture_output=True, text=True)
        assert p.returncode == 6 and "Current parallel-capable pin" not in p.stderr
    finally:
        _chmod_back(tmp_path)


def test_adopt_bind_replicates_the_whole_copy_to_gen_and_die_hosts_and_proves_bind_f(tmp_path):
    # P-POSTBIND-STAGING-PARTIAL (FABLE-FLOW-2250): bind.f names <copy>/rtl and <copy>/physical too; die-only hosts (kits/probes) need the copy; retired hosts are skipped
    C, cfg = _adopt_cfg(tmp_path)
    cfg["dies"]["s81"]["hosts"] = ["epyc8", "epyc7", "intel1", "epyc3"]
    cfg["retired_hosts"] = ["epyc3"]
    (C / "autopilot/kit_wave.json").write_text(json.dumps(cfg))
    p = PA.adopt_bind_plan(cfg, "s81", "/t/tree", "/t/tree_postbind_0101", "0101", "epyc8")
    assert p["hosts"] == ["epyc10", "intel1", "epyc7"] and p["best_effort"] == ["epyc7"] and p["copy"] == "/t/tree_postbind_0101"
    calls = []
    def run(argv, **k):
        calls.append(argv)
        if argv[0] == "ssh" and "bash -s" in argv[-1]:
            return _R(0, "ADOPT_SEAL /t/tree_bind_0101\n")
        if argv[0] == "ssh" and "rsync" in argv[-1] and " epyc7 " in argv[-1]:
            return _R(255, "", "ssh: connect to host epyc7: timed out")
        return _R(0)
    a = argparse.Namespace(die="s81", lane="L", tree="/t/tree", copy="/t/tree_postbind_0101", host="epyc8", id="u1", stamp="0101", coord=str(C))
    rc = PA.cmd_adopt_bind(a, run=run, check_fn=lambda obj, run=None: (True, "ok"))
    assert rc == 0                                                                     # an unreachable die-only host warns, it does not block
    rs = [c[-1] for c in calls if c[0] == "ssh" and "rsync" in c[-1]]
    assert len(rs) == 3 and all("--link-dest=/t/tree " in r and "--exclude=/_postbind/" in r and "/t/tree_postbind_0101/ " in r for r in rs)
    proofs = [c for c in calls if c[0] == "ssh" and c[1] == "-n" and "native_topology.json" in c[-1]]
    assert sorted(c[-2] for c in proofs) == ["epyc10", "epyc8", "intel1"] and all("/t/tree_bind_0101/bind.f" in c[-1] for c in proofs)


def test_adopt_bind_gen_host_replica_failure_still_blocks(tmp_path):
    C, cfg = _adopt_cfg(tmp_path)
    def run(argv, **k):
        if argv[0] == "ssh" and "bash -s" in argv[-1]:
            return _R(0, "ADOPT_SEAL x\n")
        return _R(23, "", "rsync boom") if ("rsync" in argv[-1] and " intel1 " in argv[-1]) else _R(0)
    a = argparse.Namespace(die="s81", lane="L", tree="/t/tree", copy="/t/c", host="epyc8", id="u", stamp="1", coord=str(C))
    assert PA.cmd_adopt_bind(a, run=run, check_fn=lambda *x, **y: (True, "")) == 2


def test_bindf_complete_sh_fails_on_a_missing_named_file(tmp_path):
    import subprocess
    d = tmp_path / "bind"
    d.mkdir()
    have = tmp_path / "have.sv"
    have.write_text("module a; endmodule\n")
    (d / "bind.f").write_text(f"{have}\n\n")
    ok = lambda: subprocess.run(["bash", "-c", "set -euo pipefail; " + PA.bindf_complete_sh(str(d))], capture_output=True, text=True)
    assert ok().returncode == 0
    (d / "bind.f").write_text(f"{have}\n{tmp_path / 'gone.sv'}\n")
    r = ok()
    assert r.returncode != 0 and "BINDF-MISSING" in r.stdout and "gone.sv" in r.stdout
    (d / "bind.f").unlink()
    assert ok().returncode == 0


def _svc_obj():
    return {"marker": {"die": "s81", "tree": "/t/new", "plan": "p/new.json",
                       "config": {"gen_hosts": ["h1", "h2"], "kit_rtl": {"mode": "bind", "bind_out": "/b"}}}}


def test_svc_check_not_applicable_off_s81():
    assert PA.svc_check({"marker": {"die": "qc"}}, {"plan": "/x"})[0] is None


@pytest.mark.parametrize("admit,blocking", [(False, True), (True, True), (True, False)])
def test_svc_check_runs_on_candidate_host_and_follows_admit(admit, blocking):
    seen = []

    def run(argv, **kw):
        seen.append((argv[-2], json.loads(kw["input"])))
        if argv[-2] == "h1":
            return types.SimpleNamespace(returncode=255, stdout="", stderr="no route")
        res = dict(admit=admit, ok=admit and blocking, blocking=blocking, why="w", conditions=["ROOT_GO_UNPROVEN"], touched=["svc_a"])
        return types.SimpleNamespace(returncode=0, stdout="AP_JSON " + json.dumps(res), stderr="")
    ok, text = PA.svc_check(_svc_obj(), {"plan": "/t/old/p.json"}, run=run)
    assert ok is admit and "ROOT_GO_UNPROVEN" in text and [h for h, _ in seen] == ["h1", "h2"]
    sent = seen[-1][1]
    assert sent["plan"] == "/t/new/p/new.json" and sent["base_plan"] == "/t/old/p.json" and sent["bind"] == "/b"
    assert set(sent["sources"]) == set(PA.SVC_SOURCES)


def test_svc_check_that_cannot_run_refuses():
    def run(argv, **kw):
        return types.SimpleNamespace(returncode=255, stdout="", stderr="x")
    assert PA.svc_check(_svc_obj(), {"plan": "/t/old/p.json"}, run=run)[0] is False


def test_svc_boot_runs_the_sent_sources(tmp_path):
    plan = tmp_path / "p.json"
    plan.write_text("{}")
    payload = json.dumps(dict(bind=str(tmp_path / "none"), tree=str(tmp_path), base_plan=str(plan), plan=str(plan),
                              sources=PA.svc_sources()))
    r = subprocess.run([sys.executable, "-I", "-c", PA.SVC_BOOT], input=payload, capture_output=True, text=True, check=True)
    res = json.loads(r.stdout.split("AP_JSON ", 1)[1])
    assert res["admit"] is True and res["ok"] is False and res["blocking"] is False


def test_svc_check_sends_every_repository_module_the_check_imports():
    """PR #1222 review: svc_arrival_check got a new import that was not sent, every s81 switch would have been refused"""
    import ast
    have = {p.stem: p for d in ("die_plan", "s81_dv/layer_prog") for p in (HERE.parent / d).glob("*.py")}
    sent = PA.svc_sources()
    for name, text in sent.items():
        for node in ast.walk(ast.parse(text)):
            mods = [a.name for a in node.names] if isinstance(node, ast.Import) else [node.module] if isinstance(node, ast.ImportFrom) and node.module else []
            for m in mods:
                assert m.split(".")[0] not in have or m.split(".")[0] + ".py" in sent, (name, m)
    got = {}
    PA.svc_check(_svc_obj(), {"plan": "/t/old/p.json"}, run=lambda cmd, input=None, **k: got.update(json.loads(input)) or subprocess.CompletedProcess(cmd, 1, "", "x"))
    assert got["sources"] == sent and set(sent) == {"svc_arrival_check.py", "gate_scope.py", "svc_cycles.py"}


def test_apply_refuses_when_svc_check_refuses(tmp_path):
    c = coord(tmp_path)
    cand = tmp_path / "cand.json"
    cand.write_text(json.dumps(_svc_obj()))
    done = []
    a = argparse.Namespace(coord=str(c), candidate=str(cand), allow_no_post_bind="t", skip_bind_check=True,
                           svc_check_fn=lambda obj, live, run=None: (False, "FAIL"))
    assert PA.cmd_apply(a, apply_fn=lambda *x, **k: done.append(1)) == 4 and not done
