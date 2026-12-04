"""NETPIPE adapter of AUTOLOOP (stdlib, nothing launched: fake world)."""
import importlib.util
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import cutreq as C  # noqa: E402
# by path, under its own name: tools/netpipe/netpipe.py (the inserter) has the same module name
_spec = importlib.util.spec_from_file_location("autoloop_netpipe_adapter", os.path.join(HERE, "netpipe.py"))
A = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(A)


def q(i, fam, cons, ask):
    return {"id": i, "family": fam, "construct": cons, "bundle": {"name": "b" + i, "from": {}, "to": {}, "bits": 64, "rtl_hint": ""},
            "evidence": {}, "ask": ask, "alternatives": []}


def req(*qs):
    return {"schema": C.REQUEST_SCHEMA, "die": "QC", "type": "cbx_q1", "plan": "abc", "iter": 0,
            "kit": {"host": "epyc13", "dir": "/s/gen/cbx_q1", "stage": "cts", "db": "x", "db_sha": "", "rt": ""},
            "clock": {}, "summary": {}, "requests": list(qs)}


def test_results_by_family_and_response_shape():
    r = req(q("1", "FF", "stage", {"stages": 2}), q("2", "LOOP", "stage", {"stages": 1}), q("3", "PORT", "multicycle", {"access_cycles": 2}),
            q("4", "RESET", "reset", {"reset_stages": 1}))
    out = A.response(r, "results/x")
    assert [x["status"] for x in out["results"]] == ["APPLIED", "REFUSED", "REFUSED", "REFUSED"]
    assert [x["reason"].split(":")[0] for x in out["results"][1:]] == ["NOT-MY-FAMILY", "NO-GENERATOR-KNOB", "NOT-MY-FAMILY"]
    assert out["results"][0]["lag"][0]["delta_cycles"] == 2 and out["results"][0]["lag"][0]["x_predicted"]
    assert out["rebuild"]["spec"] == "python3 tools/autoloop/adapters/netpipe.py rebuild --apply results/x"
    # NETPIPE-HOOK point 6: no exact block = equivalence PENDING.  A validator that still demands one may only complain about it.
    assert all(e.startswith("exact.") for e in C.check_response(out, r)), C.check_response(out, r)


def test_nothing_applied_has_no_rebuild_and_validates():
    r = req(q("2", "LOOP", "stage", {"stages": 1}))
    out = A.response(r, "results/x")
    assert out["rebuild"] == {} and C.check_response(out, r) == []


def test_empty_request():
    out = A.response(req(), "results/x")
    assert out["results"] == [] and out["rebuild"] == {} and out == A.response(req(), "results/x")


def test_probe(capsys):
    assert A.main(["probe", "--type", "cbx_q1"]) == 0
    s = json.loads(capsys.readouterr().out)["support"]
    assert s["FF"].startswith("YES") and s["LOOP"].startswith("NO")


class World:
    def __init__(self):
        self.files, self.units, self.posts = set(), [], []
        self.wait, self.word = False, ""

    def ssh(self, host, script):
        if script.startswith("test -e "):
            return subprocess.CompletedProcess([], 0 if script.split()[-1] in self.files else 1, "", "")
        if script.startswith("touch "):
            self.files.add(script.split()[1])
        if script.startswith("cat ") and script.endswith("WAIT-VISUAL-NETPIPE"):
            return subprocess.CompletedProcess([], 0 if self.wait else 1, "WAIT-VISUAL: x\nnetpipe_odb=abc\n", "")
        return subprocess.CompletedProcess([], 0, "", "")

    def run(self, argv, **kw):
        if argv[0] == "systemctl":
            return subprocess.CompletedProcess([], 3, "", "")
        if argv[0] == "systemd-run":
            self.units.append(argv)
        return subprocess.CompletedProcess([], 0, "", "")

    def verdict(self, sha):
        assert sha == "abc"
        return self.word

    def post(self, line):
        self.posts.append(line)


def test_rebuild_launches_route_holds_for_review_and_reruns(capsys):
    w, r = World(), req(q("1", "FF", "stage", {"stages": 1}))
    p = A.plan_rebuild(r)
    assert A.rebuild(r, w) == 3 and capsys.readouterr().out.startswith("LIVE-JOB")
    assert w.units[0][-3] == "route" and w.units[0][-4] == p["new"] and len(w.posts) == 1
    w.wait = True
    assert A.rebuild(r, w) == 3 and capsys.readouterr().out.startswith("HOLD: WAIT-VISUAL")
    w.word = "BAD"
    assert A.rebuild(r, w) == 3 and capsys.readouterr().out.startswith("VISUAL-BAD") and len(w.units) == 1
    w.word = "OK"
    assert A.rebuild(r, w) == 3 and capsys.readouterr().out.startswith("LIVE-JOB") and len(w.units) == 2
    w.wait = False
    assert A.rebuild(r, w) == 0
    assert "AUTOLOOP_KIT epyc13 %s\n" % p["new"] in capsys.readouterr().out and len(w.units) == 2


def test_rebuild_prepare_script_makes_a_private_opted_in_copy(tmp_path):
    kit = tmp_path / "orig" / "gen" / "cbx_q1"
    base = kit / "run" / "results" / "asap7" / "d" / "base"
    base.mkdir(parents=True)
    (kit / "config.mk").write_text("")
    (kit / "FAIL_POSTCTS").write_text("old verdict\n")
    for f in ("3_place.odb", "4_cts.odb"):
        (base / f).write_text(f)
    (kit.parent / "run_kit.sh").write_text("runner\n")
    r = req(q("1", "FF", "stage", {"stages": 1}))
    r["kit"]["dir"] = str(kit)
    p = A.plan_rebuild(r, kits=str(tmp_path / "kits"))
    os.makedirs(p["root"] + "/tool/netpipe")
    hook = p["root"] + "/tool/netpipe/netpipe_kit_hook.sh"
    with open(hook, "w") as f:
        f.write('#!/bin/sh\necho "$@" > %s/hook_args\n' % p["root"])
    os.chmod(hook, 0o755)
    subprocess.run(["bash", "-c", p["finish"]], check=True)
    new = p["new"]
    assert open(new + "/netpipe/prior/FAIL_POSTCTS").read() == "old verdict\n" and (kit / "FAIL_POSTCTS").exists()
    assert os.path.exists(new + "/netpipe/prior/4_cts.odb") and os.path.exists(new + "/run/results/asap7/d/base/3_place.odb")
    assert json.load(open(new + "/resume.json"))["start"] == "cts"
    assert "--prior-fail --request" in open(p["root"] + "/hook_args").read()


def test_next_iteration_on_a_netpiped_kit_keeps_state_and_names_the_report(tmp_path):
    root0 = tmp_path / "kits" / "cbx_q1_np_old"
    kit = root0 / "cbx_q1"
    base = kit / "run" / "results" / "asap7" / "d" / "base"
    (kit / "netpipe" / "np").mkdir(parents=True)
    (kit / "netpipe" / "prior" / "signoff").mkdir(parents=True)
    (kit / "netpipe" / "report_done").write_text("")
    (kit / "signoff").mkdir()
    (kit / "signoff" / "x").write_text("x")
    (kit / "netpipe" / "np" / "netpipe_state.json").write_text("{}")
    base.mkdir(parents=True)
    (kit / "config.mk").write_text("")
    for f in ("3_place.odb", "3_place.pre_netpipe.odb", "5_1_grt.odb"):
        (base / f).write_text(f)
    (root0 / "run_kit.orig.sh").write_text("runner\n")
    r = req(q("1", "FF", "stage", {"stages": 1}))
    r["iter"], r["kit"] = 1, {"host": "epyc13", "dir": str(kit), "stage": "grt", "db": "", "db_sha": "", "rt": ""}
    p = A.plan_rebuild(r, kits=str(tmp_path / "kits"))
    os.makedirs(p["root"] + "/tool/netpipe")
    hook = p["root"] + "/tool/netpipe/netpipe_kit_hook.sh"
    with open(hook, "w") as f:
        f.write('#!/bin/sh\necho "$@" > %s/hook_args\n' % p["root"])
    os.chmod(hook, 0o755)
    subprocess.run(["bash", "-c", p["finish"]], check=True)
    new = p["new"]
    assert open(p["root"] + "/hook_args").read().rstrip().endswith("--iter 1 --report netpipe/prior/5_1_grt.odb")
    assert os.path.exists(new + "/netpipe/prior/5_1_grt.odb") and not os.path.exists(new + "/netpipe/report_done")
    assert os.path.exists(new + "/netpipe/np/netpipe_state.json")
    assert os.path.exists(new + "/run/results/asap7/d/base/3_place.pre_netpipe.odb")
