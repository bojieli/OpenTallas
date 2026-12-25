"""TOOL-RELEASE: the qualified-release judge, the suite runner and the three flow probes, each with a mutant of the bug it exists for.

Mutants are made from THIS checkout's own modules (autopilot.py, bind.py, plan_visual_review.py) with the regression re-inserted:
  HH (df06818343d)            the bootstrap probes the source hosts through HH.run, a name the standalone script never binds
  P-KIT-REBASE-POSTBIND       kit_rebase_path checks old_base before keep and rebases generated <copy>/_postbind/out sources
  form-sha refresh / respell  the plan-visual form key changes for an unchanged form (re-keyed, or keyed on a path spelling)
"""
import json
import os
import runpy
import shutil
import stat
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
TOOLS = HERE.parent
sys.path.insert(0, str(HERE))
import rt_qualify as Q  # noqa: E402

PY = sys.executable


# ---------------------------------------------------------------- judge

def die(fails=None, warns=None, status=None, rc=None):
    fails = fails or {}
    return {"status": status or ("FAIL" if fails else "PASS"), "rc": 1 if fails else 0 if rc is None else rc, "fails": fails, "warns": warns or {}}


def test_probe_states():
    c = {"id": "p", "kind": "probe"}
    assert Q.judge_check(c, {"status": "PASS"}, {"status": "FAIL"}, {}, None)[0] == "PASS"
    assert Q.judge_check(c, {"status": "FAIL", "detail": "x"}, {"status": "PASS"}, {}, None) == ("RED", "x")
    assert Q.judge_check(c, {"status": "FAIL"}, {"status": "FAIL"}, {}, None)[0] == "KNOWN-RED"        # a shared failure still blocks
    assert Q.judge_check(c, {"status": "FAIL"}, {"status": "FAIL"}, {}, {"owner": "L", "expires": "x", "reason": "r"})[0] == "WAIVED"
    assert Q.judge_check(c, {"status": "INFRA", "detail": "ssh"}, None, {}, None)[0] == "INFRA"


def test_die_tightening_needs_a_note():
    c = {"id": "PRE:s81_head:w13s", "kind": "die"}
    ref = die(warns={"COMPOSEDROP": 3})
    cand = die(fails={"COMPOSEDROP": 3})
    st, note = Q.judge_check(c, cand, ref, {}, None)
    assert st == "TIGHTEN-NO-NOTE" and "COMPOSEDROP 0->3 (was WARN)" in note
    st, note = Q.judge_check(c, cand, ref, {"COMPOSEDROP": ["MIG-1"]}, None)
    assert st == "TIGHTEN-COVERED" and "MIG-1" in note
    assert Q.judge_check(c, die(fails={"A": 2}), die(fails={"A": 1}), {}, None)[0] == "TIGHTEN-NO-NOTE"   # more FAILs of a class
    assert Q.judge_check(c, die(fails={"A": 1}), die(fails={"A": 1}), {}, None)[0] == "PASS"            # inherited findings
    st, note = Q.judge_check(c, die(), die(fails={"B": 1}), {}, None)
    assert st == "PASS" and "loosened: B" in note
    assert Q.judge_check(c, die(status="CRASH", rc=2), die(), {}, None)[0] == "RED"
    assert Q.judge_check(c, die(), {"status": "INFRA"}, {}, None)[0] == "INFRA"
    # FABLE review B2: an uncaught exception exits 1 with no FAIL line; a traceback only the candidate shows is RED
    tb = {"status": "FAIL-UNCLASSIFIED", "rc": 1, "fails": {}, "warns": {}, "traceback": True, "detail": "NameError: name 'HH' is not defined"}
    assert Q.judge_check(c, tb, die(), {}, None)[0] == "RED"
    assert Q.judge_check(c, dict(die(fails={"A": 1}), traceback=True), die(fails={"A": 1}), {}, None)[0] == "RED"
    assert Q.judge_check(c, {"status": "TIMEOUT", "rc": 124}, die(), {}, None)[0] == "RED"            # only the candidate hangs
    assert Q.judge_check(c, {"status": "CRASH", "rc": 2}, {"status": "CRASH", "rc": 2}, {}, None, ref_passed=True)[0] == "INFRA"
    # a note with a dies list covers only those dies
    notes = {"MIG-1": {"id": "MIG-1", "classes": ["COMPOSEDROP"], "dies": ["s81"]}}
    assert Q.judge_check(dict(c, die="s81_head"), cand, ref, {"COMPOSEDROP": ["MIG-1"]}, None, notes)[0] == "TIGHTEN-NO-NOTE"
    assert Q.judge_check(dict(c, die="s81"), cand, ref, {"COMPOSEDROP": ["MIG-1"]}, None, notes)[0] == "TIGHTEN-COVERED"


def test_candidate_only_timeout_is_retried_before_red(tmp_path, monkeypatch):
    calls = []

    def runner(c, rt, work, timeout, ref=""):
        calls.append((Path(rt).name, timeout))
        if Path(rt).name == "cand" and len([x for x in calls if x[0] == "cand"]) == 1:
            return {"status": "TIMEOUT", "rc": 124, "detail": "slow host"}
        return {"status": "PASS", "rc": 0, "fails": {}, "warns": {}}
    monkeypatch.setattr(Q, "run_die", runner)
    suite = tmp_path / "s.json"
    suite.write_text(json.dumps({"id": "t", "checks": [{"id": "PRE:x", "kind": "die", "die": "x", "timeout_s": 10, "cmd": "true"}]}))
    (tmp_path / "cand").mkdir(); (tmp_path / "ref").mkdir()
    q = Q.qualify(tmp_path / "cand", tmp_path / "ref", suite, work=tmp_path / "w", self_check=False)
    assert q["verdict"] == "GREEN" and ("cand", 20) in calls and "first_try" in q["checks"][0]


def test_shared_failure_is_infra_when_the_reference_passed_it_before():
    c = {"id": "p", "kind": "command"}
    assert Q.judge_check(c, {"status": "FAIL"}, {"status": "FAIL"}, {}, None, ref_passed=True)[0] == "INFRA"
    assert Q.judge_check(c, {"status": "TIMEOUT"}, None, {}, None)[0] == "INFRA"


@pytest.mark.parametrize("runner, crash", [(Q.run_die, "CRASH"), (Q.run_command, "FAIL")])
def test_admission_refusal_is_infra(runner, crash, tmp_path):
    refusal = "NOT-RUN every requested host is draining: intel1 DRAINING"
    check = {"cmd": f"echo {refusal} >&2; exit 78"}
    result = runner(check, tmp_path, tmp_path, 10)
    assert result["status"] == "INFRA"
    assert refusal in result["detail"]
    assert runner({"cmd": "echo tool crashed >&2; exit 78"}, tmp_path, tmp_path, 10)["status"] == crash
    assert runner({"cmd": f"echo {refusal} >&2; exit 2"}, tmp_path, tmp_path, 10)["status"] == crash


def test_verdict_order():
    assert Q.verdict([{"state": "PASS"}, {"state": "TIGHTEN-COVERED"}]) == "GREEN-MIGRATION"
    assert Q.verdict([{"state": "PASS"}, {"state": "INFRA"}]) == "INFRA"
    assert Q.verdict([{"state": "INFRA"}, {"state": "KNOWN-RED"}]) == "RED"
    assert Q.verdict([{"state": "PASS"}, {"state": "WAIVED"}]) == "GREEN"
    assert Q.verdict([]) == "INFRA"
    ok = {"version": Q.VERSION, "verdict": "GREEN-MIGRATION", "tier": "full", "only": [], "checks": [{"state": "PASS"}], "cand": "x"}
    assert Q.promotable(ok, "x") and not Q.promotable(ok, "y") and not Q.promotable(dict(ok, verdict="INFRA"))
    assert not Q.promotable(dict(ok, tier="fast")) and not Q.promotable(dict(ok, only=["A"])) and not Q.promotable(dict(ok, checks=[]))


def test_parse_findings_and_migrations(tmp_path):
    f, w, lines = Q.parse_findings("x\nFAIL COMPOSEDROP hd_host_e a\nWARN ADVISORY y\n  FAIL GENDRY-SKIPPED 91\nFAIL COMPOSEDROP b\n")
    assert f == {"COMPOSEDROP": 2, "GENDRY-SKIPPED": 1} and w == {"ADVISORY": 1} and len(lines) == 3
    m = tmp_path / "tools/release/migrations"
    m.mkdir(parents=True)
    (m / "a.json").write_text(json.dumps({"id": "MIG-A", "classes": ["COMPOSEDROP"], "action": "add drop list", "owner": "L",
                                          "expires": "2999-01-01T00:00:00+00:00"}))
    (m / "b.json").write_text(json.dumps({"id": "MIG-B", "classes": ["X"], "expires": "2999-01-01T00:00:00+00:00"}))   # no action: not a note
    (m / "c.json").write_text(json.dumps({"id": "MIG-C", "classes": ["Y"], "action": "a"}))                         # no expiry: not a note
    (m / "d.json").write_text(json.dumps({"id": "MIG-D", "classes": ["Z"], "action": "a", "expires": "2001-01-01T00:00:00+00:00"}))
    cover, notes = Q.migrations(tmp_path)
    assert cover == {"COMPOSEDROP": ["MIG-A"]} and list(notes) == ["MIG-A"]


def test_waivers_need_owner_reason_and_an_expiry_within_48h(tmp_path):
    import datetime as dt
    soon = (dt.datetime.now(dt.timezone.utc) + dt.timedelta(hours=3)).isoformat()
    w = tmp_path / "w.json"
    w.write_text(json.dumps({"waivers": [{"check": "A", "owner": "L", "reason": "r", "expires": soon},
                                         {"check": "B", "owner": "L", "reason": "r", "expires": "2000-01-01T00:00:00+00:00"},
                                         {"check": "C", "reason": "r", "expires": soon},
                                         {"check": "D", "owner": "L", "reason": "r", "expires": "2999-01-01T00:00:00+00:00"}]}))
    assert list(Q.waivers(w)) == ["A"]


def test_qualifier_retains_canonical_snapshot_path(tmp_path):
    data = tmp_path / "hub-only-storage"
    data.mkdir()
    shutil.copy2(Q.__file__, data / "rt_qualify.py")
    alias = tmp_path / "fleet-runtime"
    alias.symlink_to(data, target_is_directory=True)
    scope = runpy.run_path(str(alias / "rt_qualify.py"))
    assert scope["HERE"] == alias


def test_suite_file_is_valid():
    s = Q.load_suite()
    kinds = {c["kind"] for c in s["checks"]}
    assert {"probe", "command", "die"} <= kinds
    assert {c["die"] for c in s["checks"] if c["kind"] == "die"} == {"s81", "s81_head", "qwen_compute", "qwen_kvsys"}
    ids = {c["id"] for c in s["checks"]}
    assert {"BOOT-MULTISRC", "KIT-REBASE-POSTBIND", "PVR-RECEIPT"} <= ids
    for c in s["checks"]:
        if c["kind"] == "probe":
            assert (HERE / "probes" / f"{c['probe']}.py").is_file()


# ---------------------------------------------------------------- end to end on fake rts

def fake_rt(root, name, files):
    d = root / name
    for rel, text in files.items():
        p = d / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text)
    return d


def test_qualify_end_to_end(tmp_path, monkeypatch):
    probes = tmp_path / "probes"
    probes.mkdir()
    (probes / "flag.py").write_text(
        "import argparse,json\nfrom pathlib import Path\nap=argparse.ArgumentParser();ap.add_argument('--rt');ap.add_argument('--work');"
        "ap.add_argument('--args')\na=ap.parse_args()\nok=(Path(a.rt)/'ok').exists()\n"
        "print(json.dumps({'status':'PASS' if ok else 'FAIL','detail':'flag'}))\n")
    monkeypatch.setattr(Q, "PROBES", probes)
    suite = tmp_path / "suite.json"
    suite.write_text(json.dumps({"id": "t", "checks": [
        {"id": "P1", "kind": "probe", "probe": "flag"},
        {"id": "PRE:d", "kind": "die", "die": "d", "cmd": "cat {rt}/pre.out; exit $(cat {rt}/pre.rc)"},
        {"id": "HEAVY", "kind": "command", "tier": "full", "cmd": "echo DONE-MARK", "pass_marker": "^DONE-MARK$"}]}))
    rt = tmp_path / "rt"
    ref = fake_rt(rt, "aaaaaaaaaaaa", {"ok": "", "pre.out": "WARN COMPOSEDROP x\n", "pre.rc": "0"})
    good = fake_rt(rt, "bbbbbbbbbbbb", {"ok": "", "pre.out": "WARN COMPOSEDROP x\n", "pre.rc": "0"})
    tight = fake_rt(rt, "cccccccccccc", {"ok": "", "pre.out": "FAIL COMPOSEDROP x\n", "pre.rc": "1"})
    noted = fake_rt(rt, "dddddddddddd", {"ok": "", "pre.out": "FAIL COMPOSEDROP x\n", "pre.rc": "1",
                                         "tools/release/migrations/m.json": json.dumps({"id": "MIG-CD", "classes": ["COMPOSEDROP"], "action": "a", "expires": "2999-01-01T00:00:00+00:00"})})
    broken = fake_rt(rt, "eeeeeeeeeeee", {"pre.out": "Traceback (most recent call last):\nTypeError: x\n", "pre.rc": "2"})
    hh = fake_rt(rt, "ffffffffffff", {"ok": "", "pre.out": "Traceback (most recent call last):\nNameError: name 'HH' is not defined\n", "pre.rc": "1"})
    q = Q.qualify(good, ref, suite, work=tmp_path / "w")
    assert q["verdict"] == "GREEN" and [c["state"] for c in q["checks"]] == ["PASS", "PASS", "PASS"]
    assert Q.qualify(tight, ref, suite, work=tmp_path / "w")["verdict"] == "RED"
    q = Q.qualify(noted, ref, suite, work=tmp_path / "w")
    assert q["verdict"] == "GREEN-MIGRATION" and "MIG-CD" in q["migrations"]
    q = Q.qualify(broken, ref, suite, work=tmp_path / "w")
    assert q["verdict"] == "RED" and {c["id"]: c["state"] for c in q["checks"]} == {"P1": "RED", "PRE:d": "RED", "HEAVY": "PASS"}
    q = Q.qualify(hh, ref, suite, work=tmp_path / "w")
    assert q["verdict"] == "RED" and {c["id"]: c["state"] for c in q["checks"]}["PRE:d"] == "RED"
    assert len(Q.qualify(good, ref, suite, tier="fast", work=tmp_path / "w")["checks"]) == 2
    out = tmp_path / "q.json"
    assert Q.main(["run", "--cand", str(good), "--ref", str(ref), "--suite", str(suite), "--out", str(out), "--work", str(tmp_path / "w")]) == 0
    assert Q.main(["judge", str(out)]) == 0


# ---------------------------------------------------------------- probes against this checkout and its mutants

def rt_copy(tmp_path, name, rels, mutate=None):
    """an rt-shaped dir holding this checkout's files (rels), with an optional text mutation of one of them"""
    d = tmp_path / name
    for rel in rels:
        (d / rel).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(TOOLS.parent / rel, d / rel)
    if mutate:
        rel, old, new = mutate
        t = (d / rel).read_text()
        assert old in t, f"mutation anchor missing in {rel}"
        (d / rel).write_text(t.replace(old, new, 1))
    return d


def probe(name, rt, work, args):
    p = subprocess.run([PY, "-I", str(HERE / "probes" / f"{name}.py"), "--rt", str(rt), "--work", str(work), "--args", json.dumps(args)],
                       capture_output=True, text=True, timeout=600, env=dict(os.environ))
    return Q.last_json(p.stdout) or {"status": "NONE", "detail": p.stdout + p.stderr}


FAKE_SSH = r'''#!/usr/bin/env python3
import os, subprocess, sys
a = sys.argv[1:]; i = 0; host = None
while i < len(a):
    if a[i] in ("-o",): i += 2; continue
    if a[i].startswith("-"): i += 1; continue
    host = a[i]; break
cmd = a[i + 1] if i + 1 < len(a) else ""
if host == "missing":
    sys.exit(1)
cmd = cmd.replace(os.environ["FAKE_DEST"], os.environ["FAKE_HOLDER"] + os.environ["FAKE_DEST"])
sys.exit(subprocess.run(["sh", "-c", cmd]).returncode)
'''

BOOT_FILES = ["tools/autopilot/autopilot.py", "tools/autopilot/signoff_chain.py", "tools/die_plan/kit_preflight.py", "tools/die_plan/lec.py"]


@pytest.fixture
def fake_ssh(tmp_path, monkeypatch):
    b = tmp_path / "bin"
    b.mkdir()
    (b / "ssh").write_text(FAKE_SSH)
    (b / "ssh").chmod((b / "ssh").stat().st_mode | stat.S_IEXEC)
    dest, holder = tmp_path / "dest", tmp_path / "holder"
    monkeypatch.setenv("PATH", f"{b}:{os.environ['PATH']}")
    monkeypatch.setenv("FAKE_DEST", str(dest))
    monkeypatch.setenv("FAKE_HOLDER", str(holder))
    monkeypatch.setenv("OT_RELEASE_PROBE_TEST", "1")
    return {"hosts": ["missing", "holder"], "dest_root": str(dest), "test_scratch_prefix": str(tmp_path)}


def test_bootstrap_probe_passes_here_and_catches_hh(tmp_path, fake_ssh):
    rt = rt_copy(tmp_path, "rt_ok", BOOT_FILES)
    r = probe("bootstrap_multisource", rt, tmp_path / "w1", fake_ssh)
    assert r["status"] == "PASS", r
    hh = rt_copy(tmp_path, "rt_hh", BOOT_FILES, ("tools/autopilot/autopilot.py", "probe=subprocess.run([\"ssh\"", "probe=HH.run([\"ssh\""))
    r = probe("bootstrap_multisource", hh, tmp_path / "w2", fake_ssh)
    assert r["status"] == "FAIL" and "name 'HH' is not defined" in r["detail"], r
    one = dict(fake_ssh, hosts=["holder"])
    assert probe("bootstrap_multisource", rt, tmp_path / "w3", one)["status"] == "INFRA"


KEEP_FIRST = '''    for k in keep:
        if _rel_under(q, k) is not None or _rel_under(orig, kit_staged_original(k)) is not None:
            return str(p)
    for cand in (q, orig):'''



def test_kit_rebase_probe_passes_here_and_catches_postbind(tmp_path):
    fx = {"fixture": str(HERE / "fixtures/kit_rebase.json")}
    rt = tmp_path / "rt_ok"
    (rt / "tools").mkdir(parents=True)
    os.symlink(TOOLS / "die_plan", rt / "tools/die_plan")
    assert probe("kit_rebase", rt, tmp_path / "w1", fx)["status"] == "PASS"
    src = (TOOLS / "die_plan/bind.py").read_text()
    assert KEEP_FIRST in src
    old = src.replace(KEEP_FIRST, "    for cand in (q, orig):", 1).replace(
        "            if r.parts and KIT_GENERATED_TOP(r.parts[0]):\n                return str(p)\n", "", 1)
    bad = tmp_path / "rt_bad/tools/die_plan"
    bad.mkdir(parents=True)
    for p in (TOOLS / "die_plan").glob("*.py"):
        if p.name != "bind.py":
            os.symlink(p, bad / p.name)
    (bad / "bind.py").write_text(old)
    r = probe("kit_rebase", tmp_path / "rt_bad", tmp_path / "w2", fx)
    assert r["status"] == "FAIL" and "_postbind/out/rtl/bind_cells.sv" in r["detail"], r


PVR = "tools/autopilot/plan_visual_review.py"


def test_pvr_probe_passes_here_and_catches_respell_and_rekey(tmp_path):
    fx = str(HERE / "fixtures/pvr_receipts.json")
    rt = rt_copy(tmp_path, "rt_ok", [PVR])
    assert probe("pvr_receipt", rt, tmp_path / "w1", {"fixture": fx, "ref": str(rt)})["status"] == "PASS"
    # the pre-90f7d7faab12 key: the post-bind copy spelling re-keys the form
    respell = rt_copy(tmp_path, "rt_respell", [PVR], (PVR, "if stable and postbind is not None:", "if False:"))
    r = probe("pvr_receipt", respell, tmp_path / "w2", {"fixture": fx, "ref": str(rt)})
    assert r["status"] == "FAIL" and "RESPELL" in r["detail"], r
    # a form-sha refresh: a new key with no legacy match loses every receipt the reference honours
    rekey = rt_copy(tmp_path, "rt_rekey", [PVR], (PVR, '"source": source_manifest or spec.get("src_sha") or ""}',
                                                  '"source": source_manifest or spec.get("src_sha") or "", "v": 2}'))
    r = probe("pvr_receipt", rekey, tmp_path / "w3", {"fixture": fx, "ref": str(rt)})
    assert r["status"] == "FAIL" and "EXACT" in r["detail"], r


def test_default_flip_probe_needs_a_per_die_ab_record(tmp_path):
    import subprocess
    probe = Path(Q.__file__).with_name("probes") / "default_flip.py"

    def tree(name, val, extra=""):
        t = tmp_path / name
        (t / "tools/die_plan").mkdir(parents=True)
        (t / "tools/die_plan/cts.py").write_text(f'import os\nX = os.environ.get("OT_CTS_MULTISCENE", "{val}")\n' + extra)
        (t / "physical/common_flow").mkdir(parents=True)
        (t / "physical/common_flow/run.sh").write_text('echo ${OT_NEWKNOB:-1}\n' if extra else "true\n")
        return t

    def run(cand, ref):
        p = subprocess.run([sys.executable, "-I", str(probe), "--rt", str(cand), "--args", json.dumps({"ref": str(ref)})], capture_output=True, text=True)
        return json.loads(p.stdout.strip().splitlines()[-1])

    ref = tree("ref", "0")
    assert run(tree("same", "0", extra="Y = 1\n"), ref)["status"] == "PASS"        # a new knob / site is no flip
    flip = tree("flip", "1")
    r = run(flip, ref)
    assert r["status"] == "FAIL" and "OT_CTS_MULTISCENE 0->1" in r["detail"]
    (flip / "tools/release/ab").mkdir(parents=True)
    (flip / "tools/release/ab/AB-MS.json").write_text(json.dumps({"id": "AB-MS", "knob": "OT_CTS_MULTISCENE", "to": "1", "evidence": {}}))
    assert run(flip, ref)["status"] == "FAIL"                                       # no per-die evidence: not a record
    (flip / "tools/release/ab/AB-MS.json").write_text(json.dumps({"id": "AB-MS", "knob": "OT_CTS_MULTISCENE", "to": "1", "tool_ab": {"exempt": "test"},
                                                                  "evidence": {"s81": "PILOT-TOOLPLACE routed A/B t12: B DRC0, hold +"}}))
    r = run(flip, ref)
    assert r["status"] == "PASS" and "AB-MS" in r["detail"]


def test_default_flip_probe_needs_tests_and_a_crash_free_smoke_not_an_ab_record(tmp_path):
    """COORD ruling 506f8ff (owner): no A/B requirement for tool defaults; the tool's tests pass + a smoke kit to CTS on one unclosed type, no crash."""
    import subprocess
    probe = Path(Q.__file__).with_name("probes") / "default_flip.py"

    def tree(name, val):
        t = tmp_path / name
        (t / "tools/die_plan").mkdir(parents=True)
        (t / "tools/die_plan/cts.py").write_text(f'import os\nX = os.environ.get("OT_CTS_MULTISCENE", "{val}")\n')
        return t

    def run(cand, ref):
        p = subprocess.run([sys.executable, "-I", str(probe), "--rt", str(cand), "--args", json.dumps({"ref": str(ref)})], capture_output=True, text=True)
        return json.loads(p.stdout.strip().splitlines()[-1])

    ref, flip = tree("ref", "0"), tree("flip", "1")
    assert run(flip, ref)["status"] == "FAIL"                                       # nothing cited
    (flip / "tools/release/flips").mkdir(parents=True)
    rec = {"id": "F1", "knob": "OT_CTS_MULTISCENE", "to": "1", "owner": "TOOL-X", "tests": "ot-push-main PUSHED abc, test_cts.py 12 passed",
           "smoke": {"die": "s81", "type": "slice_station__t12", "stage": "cts", "crash": False, "evidence": "hub post TOOL-X 07:10"},
           "tool_ab": {"exempt": "test"}}
    path = flip / "tools/release/flips/F1.json"
    for bad in (dict(rec, tests=""), dict(rec, smoke=dict(rec["smoke"], crash=True)), dict(rec, smoke=dict(rec["smoke"], stage="place")),
                dict(rec, smoke=dict(rec["smoke"], type="")), dict(rec, knob="OT_OTHER")):
        path.write_text(json.dumps(bad))
        assert run(flip, ref)["status"] == "FAIL", bad
    path.write_text(json.dumps(rec))                                                # no tools/release/ab record anywhere
    r = run(flip, ref)
    assert r["status"] == "PASS" and "F1" in r["detail"] and not (flip / "tools/release/ab").exists()


def test_default_flip_probe_sees_a_no_fallback_read_gain_a_default(tmp_path):
    """HEAD-HOLDFLIP-R1 11-29: env.get("OT_X") (no fallback: unset) -> env.get("OT_X", "1") flips the default and needs an A/B record;
    -> env.get("OT_X", "") does not."""
    import subprocess
    probe = Path(Q.__file__).with_name("probes") / "default_flip.py"

    def tree(name, call):
        t = tmp_path / name
        (t / "tools/die_plan").mkdir(parents=True)
        (t / "tools/die_plan/gp.py").write_text(f"import os\ndef on(env):\n    return ({call} or '').strip() == '1'\n")
        return t

    def run(cand, ref):
        p = subprocess.run([sys.executable, "-I", str(probe), "--rt", str(cand), "--args", json.dumps({"ref": str(ref)})], capture_output=True, text=True)
        return json.loads(p.stdout.strip().splitlines()[-1])

    ref = tree("ref", 'env.get("OT_HAT")')
    assert run(tree("empty", 'env.get("OT_HAT", "")'), ref)["status"] == "PASS"
    assert run(tree("getenv", 'os.getenv("OT_HAT")'), ref)["status"] == "PASS"
    kwd = run(tree("kwd", 'os.getenv("OT_HAT", default="1")'), ref)
    assert kwd["status"] == "FAIL" and "OT_HAT ->1" in kwd["detail"], kwd
    off = run(ref, tree("lit1", 'env.get("OT_HAT", "1")'))                      # literal default removed: a flip too
    assert off["status"] == "FAIL" and "OT_HAT 1->" in off["detail"], off
    # a bare read added beside a literal read of the same knob is no flip (mixed set)
    mref = tree("mref", 'env.get("OT_HAT", "1")')
    mix = tree("mix", 'env.get("OT_HAT", "1")')
    (mix / "tools/die_plan/gp.py").write_text((mix / "tools/die_plan/gp.py").read_text() + "Y = os.environ.get('OT_HAT')\n")
    assert run(mix, mref)["status"] == "PASS"
    flip = tree("flip", 'env.get("OT_HAT", "1")')
    r = run(flip, ref)
    assert r["status"] == "FAIL" and "OT_HAT ->1" in r["detail"], r
    (flip / "tools/release/ab").mkdir(parents=True)
    (flip / "tools/release/ab/AB-HAT.json").write_text(json.dumps({"id": "AB-HAT", "knob": "OT_HAT", "to": "1",
                                                                   "evidence": {"s81_head": "pilot KEEP"}, "owner": "X", "tool_ab": {"exempt": "test"}}))
    r = run(flip, ref)
    assert r["status"] == "PASS" and "AB-HAT" in r["detail"], r


def test_default_flip_takes_the_candidates_own_rule_when_it_is_looser(tmp_path):
    """SHARED-GATES 11-29 (rt 2797a86203fc): the qualifier's DEFAULT-FLIP rule is the reference's; a candidate carrying a looser rule is judged by it too"""
    def tree(name, val):
        t = tmp_path / name
        (t / "tools/die_plan").mkdir(parents=True)
        (t / "tools/die_plan/cts.py").write_text(f'import os\nX = os.environ.get("OT_LAYOUT_RENDER_TOTAL_S", "{val}")\n')
        return t
    ref, cand = tree("ref", "1000"), tree("cand", "10800")
    chk = {"id": "DEFAULT-FLIP", "kind": "probe", "probe": "default_flip", "args": {"ref": "{ref}"}}
    assert Q.run_probe(chk, str(cand), str(tmp_path / "w"), 60, ref=str(ref))["status"] == "FAIL"          # the qualifier's rule: no record
    own = cand / "tools/release/probes"
    own.mkdir(parents=True)
    (own / "default_flip.py").write_text('import json\nprint(json.dumps({"status": "PASS", "detail": "tests + smoke cited", "data": {}}))\n')
    r = Q.run_probe(chk, str(cand), str(tmp_path / "w"), 60, ref=str(ref))
    assert r["status"] == "PASS" and "candidate's own" in r["detail"] and "OT_LAYOUT_RENDER_TOTAL_S" in r["qualifier_rule"]
    (own / "default_flip.py").write_text('import json\nprint(json.dumps({"status": "FAIL", "detail": "still no record", "data": {}}))\n')
    assert Q.run_probe(chk, str(cand), str(tmp_path / "w"), 60, ref=str(ref))["status"] == "FAIL"           # a candidate rule that also fails never rescues it


def test_work_dir_is_unique_per_process_so_self_suite_cannot_collide(tmp_path, monkeypatch):
    """rt 2797a86203fc: the SELF-SUITE subprocess and the main run started in the same second and shared one work dir (LEC 'Unexpected EOF in JSON file')"""
    monkeypatch.setattr(Q, "run_command", lambda c, rt, work, timeout, ref="": {"status": "FAIL", "rc": 1, "detail": "x"})
    suite = tmp_path / "s.json"
    suite.write_text(json.dumps({"id": "t", "checks": [{"id": "LEC:x", "kind": "command", "timeout_s": 10, "cmd": "true"}]}))
    (tmp_path / "cand").mkdir(); (tmp_path / "ref").mkdir()
    q = Q.qualify(tmp_path / "cand", tmp_path / "ref", suite, work=tmp_path / "w", self_check=False)
    assert q["checks"][0]["work"].endswith(f"-{os.getpid()}")


def test_repo_ab_and_migration_notes_for_layout_render_and_rstreach_are_valid():
    ab = json.loads((HERE / "ab/layout-render-total-s-1129.json").read_text())
    assert ab["knob"] == "OT_LAYOUT_RENDER_TOTAL_S" and ab["to"] == "10800" and ab["evidence"] and all(v.strip() for v in ab["evidence"].values())
    cover, notes = Q.migrations(HERE.parents[1])
    assert "RSTREACH" in cover and notes["MIG-RSTREACH-1129"]["owner"] == "KV-INT-R3" and "qwen_kvsys" in notes["MIG-RSTREACH-1129"]["dies"]


def test_default_flip_turning_a_tool_on_needs_a_tool_ab_no_harm_verdict(tmp_path):
    """TOOL-AB (OWNER 11-29): turn-on = no measured harm on the early-stage on / off comparison; switch-off needs nothing; die plans are not read"""
    import subprocess
    probe = Path(Q.__file__).with_name("probes") / "default_flip.py"
    kw = ('X_DEFAULT_DIES = ("s81",)\n\ndef x_default(cfg, die, item):\n    d = cfg["dies"][die]\n'
          '    if die not in X_DEFAULT_DIES or d.get("x_default", True) is False:\n        return {}\n    return {"OT_X": "1"}\n')

    def tree(name, gen, kit=""):
        t = tmp_path / name
        (t / "tools/die_plan").mkdir(parents=True)
        (t / "tools/autopilot").mkdir(parents=True)
        (t / "tools/die_plan/gen_phys.py").write_text("import os\n" + gen)
        (t / "tools/autopilot/kit_wave.py").write_text(kit)
        return t

    def run(cand, ref):
        p = subprocess.run([sys.executable, "-I", str(probe), "--rt", str(cand), "--args", json.dumps({"ref": str(ref)})], capture_output=True, text=True)
        return json.loads(p.stdout.strip().splitlines()[-1])

    ref = tree("ref", "")
    # a new opt-out tool (also through a name), a new die default, and an opt-in die default
    for name, gen, kit, knob in (("opt", 'def f():\n    return os.environ.get("OT_T", "").strip() == "0"\n', "", "OT_T"),
                                 ("var", 'def f():\n    v = os.environ.get("OT_V", "").strip()\n    return v != "0"\n', "", "OT_V"),
                                 ("die", "", kw, "OT_X"), ("dct", 'S_DEFAULT = {"OT_S": "move", "OT_S_K": "2"}\n', "", "OT_S")):
        r = run(tree(name, gen, kit), ref)                     # the release only reports: unrelated fixes are never held back
        assert r["status"] == "PASS" and "UNMEASURED TURN-ON" in r["detail"] and knob in r["detail"], (name, r)
    assert run(tree("optin", "", kw.replace('d.get("x_default", True) is False', 'd.get("x_default") is not True')), ref)["status"] == "PASS"
    assert run(ref, tree("was_on", "", kw))["status"] == "PASS"                          # switch-off
    cand = tree("cov", "", kw)
    (cand / "tools/release/flips").mkdir(parents=True)
    (cand / "tools/release/tool_ab/verdicts").mkdir(parents=True)
    rec = cand / "tools/release/flips/F.json"
    v = cand / "tools/release/tool_ab/verdicts/x-1130.json"
    rec.write_text(json.dumps({"id": "F", "knob": "OT_X (die default)", "tool_ab": "tools/release/tool_ab/verdicts/x-1130.json"}))
    for status, knob, left in (("HARM", "OT_X", 1), ("INCOMPLETE", "OT_X", 1), ("NO-HARM", "OT_Y", 1), ("NO-HARM", "OT_X", 0)):
        v.write_text(json.dumps({"knob": knob, "status": status}))
        assert len(run(cand, ref)["data"]["turned_on"]) == left, (status, knob)
    # opt-in reads are not turn-ons (OT_TOOLPLACE_BOUND_UM shape; a name that is also a truth test)
    optin = ('def f(env):\n    bound = env.get("OT_B", "").strip()\n    bound = "" if bound == "0" else bound\n    return [bound] if bound else []\n'
             'def g():\n    name = (os.environ.get("OT_N", "") or "").strip()\n    if not name or name == "off":\n        return 1\n')
    assert not run(tree("optin_read", optin), ref)["data"]["turned_on"]


def test_default_on_push_check_judges_only_the_pushed_delta(tmp_path):
    import subprocess
    sys.path.insert(0, str(Path(Q.__file__).with_name("probes")))
    import default_flip as D
    r = tmp_path / "repo"
    (r / "tools/die_plan").mkdir(parents=True)

    def git(*a):
        subprocess.run(["git", "-C", str(r), "-c", "user.name=t", "-c", "user.email=t@t", *a], check=True, capture_output=True)

    def commit(path, text):
        (r / path).parent.mkdir(parents=True, exist_ok=True)
        (r / path).write_text(text)
        git("add", path)
        git("commit", "-qm", path)
        return subprocess.run(["git", "-C", str(r), "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()

    git("init", "-q")
    read = 'import os\ndef f():\n    return os.environ.get("OT_K", "1") != "0"\n'
    c0 = commit("tools/die_plan/a.py", "x = 1\n")
    c1 = commit("tools/die_plan/a.py", read)                       # lane A turns a tool on: refused for A
    assert D.push_check(r, c0, c1) and "OT_K" in D.push_check(r, c0, c1)[0]
    c2 = commit("tools/die_plan/b.py", "y = 2\n")                  # a later unrelated fix on top: its delta is clean
    assert D.push_check(r, c1, c2) == []
    c3 = commit("tools/die_plan/b.py", read)                       # a second read of an already-on knob is no turn-on
    assert D.push_check(r, c2, c3) == []
    c4 = commit("tools/die_plan/c.py", read.replace("OT_K", "OT_Z"))
    assert D.push_check(r, c3, c4)
    c5 = commit("tools/release/flips/z.json", '{"id": "z", "knob": "OT_Z", "tool_ab": {"exempt": "test"}}')
    assert D.push_check(r, c3, c5) == []


def test_pick_host_moves_an_overloaded_die_check_to_an_idle_host_that_has_the_inputs():
    import types
    state = {"epyc13": ("210 1 1", True), "epyc7": ("40 1 1", True), "epyc2": ("5 1 1", False)}

    def call(host, argv, timeout):
        load, ok = state[host][0].split()[0], state[host][1]
        nproc = 96
        out = f"LOAD {load} {nproc}\n" + ("" if ok else "MISSING /x\n")
        return types.SimpleNamespace(stdout=out, stderr="", tool_rc=0), ""
    c = {"id": "G0:x", "kind": "die", "host": "epyc13", "alt_hosts": ["epyc7", "epyc2"],
         "cmd": "ot-run --crit --hosts epyc13 --dir {work} -- bash p.sh /srv/opentallas-scratch2/claude/kw45/snap"}
    m = Q.pick_host(c, call)
    assert m["host"] == "epyc7" and "--hosts epyc7" in m["cmd"] and "--hosts epyc13" not in m["cmd"] and m["moved_from"] == "epyc13"
    # epyc2 is idlest but lacks the input: never chosen
    state["epyc13"] = ("50 1 1", True)          # home under the load gate: stay
    assert Q.pick_host(c, call) is c
    state["epyc13"] = ("210 1 1", True); state["epyc7"] = ("200 1 1", True)      # no real gain: stay
    assert Q.pick_host(c, call) is c
    assert Q.pick_host({"id": "p", "kind": "probe", "host": "epyc13", "alt_hosts": ["epyc7"]}, call)["host"] == "epyc13"


def test_die_checks_pass_the_load_cap_and_name_alternates():
    for c in Q.load_suite()["checks"]:
        if c["kind"] == "die" and c.get("host"):
            assert "ot-run --crit --priority plan" in c["cmd"] and c["alt_hosts"] and c["host"] not in c["alt_hosts"]


def test_alternate_host_that_cannot_take_the_job_falls_back_to_the_home_host(tmp_path, monkeypatch):
    """880d394b2993 SELF-SUITE went INFRA: the alternate was draining / lacked the rt.  The check must run on its own host then."""
    seen = []

    def runner(c, rt, work, timeout, ref=""):
        seen.append(c["host"])
        if c["host"] == "epyc7":
            return {"status": "INFRA", "rc": 78, "detail": "NOT-RUN every requested host is draining"}
        return {"status": "PASS", "rc": 0, "fails": {}, "warns": {}}
    monkeypatch.setattr(Q, "run_die", runner)
    monkeypatch.setattr(Q, "clean_remote", lambda host, wd: None)
    monkeypatch.setattr(Q, "pick_host", lambda c, call=None, need_rt=(): dict(c, host="epyc7", moved_from=c["host"]))
    suite = tmp_path / "s.json"
    suite.write_text(json.dumps({"id": "t", "checks": [{"id": "PRE:x", "kind": "die", "die": "x", "host": "epyc13", "alt_hosts": ["epyc7"],
                                                         "timeout_s": 10, "cmd": "true"}]}))
    (tmp_path / "cand").mkdir(); (tmp_path / "ref").mkdir()
    q = Q.qualify(tmp_path / "cand", tmp_path / "ref", suite, work=tmp_path / "w", self_check=False)
    assert q["verdict"] == "GREEN" and "epyc13" in seen and q["checks"][0]["host"] == "epyc13" and "moved_failed" in q["checks"][0]


def test_draining_home_host_moves_the_check_to_an_alternate(tmp_path, monkeypatch):
    """RT-DISK-1204: LEC on a draining epyc2 (load too low for pick_host) made every qualification INFRA."""
    seen = []

    def runner(c, rt, work, timeout, ref=""):
        seen.append(c["host"])
        if c["host"] == "epyc2":
            return {"status": "INFRA", "rc": 78, "detail": "NOT-RUN every requested host is draining"}
        assert "--hosts epyc7" in c["cmd"]
        return {"status": "PASS", "rc": 0, "fails": {}, "warns": {}}
    monkeypatch.setattr(Q, "run_die", runner)
    monkeypatch.setattr(Q, "clean_remote", lambda host, wd: None)
    monkeypatch.setattr(Q, "pick_host", lambda c, call=None, need_rt=(): c)
    suite = tmp_path / "s.json"
    suite.write_text(json.dumps({"id": "t", "checks": [{"id": "PRE:x", "kind": "die", "die": "x", "host": "epyc2", "alt_hosts": ["epyc7"],
                                                         "timeout_s": 10, "cmd": "ot-run --hosts epyc2"}]}))
    (tmp_path / "cand").mkdir(); (tmp_path / "ref").mkdir()
    q = Q.qualify(tmp_path / "cand", tmp_path / "ref", suite, work=tmp_path / "w", self_check=False)
    assert q["verdict"] == "GREEN" and q["checks"][0]["host"] == "epyc7" and "epyc2" in seen


def test_missing_snapshot_is_infra_not_a_candidate_failure():
    out = "python3: can't open file '/srv/opentallas-scratch2/claude/rt/abc/tools/fleet/ot-run': [Errno 2] No such file or directory"
    assert Q.infra_reason(out, 2).startswith(Q.NO_SNAPSHOT)
    assert not Q.infra_reason("usage error", 2)


def test_pick_host_needs_the_runtime_on_the_alternate():
    import types

    def call(host, argv, timeout):
        miss = host == "epyc7" and "/rt/cand" in " ".join(argv)
        return types.SimpleNamespace(stdout=("LOAD 5 96\n" if host != "epyc13" else "LOAD 300 96\n") + ("MISSING /rt/cand\n" if miss else ""),
                                     stderr="", tool_rc=0), ""
    c = {"id": "G0:x", "kind": "die", "host": "epyc13", "alt_hosts": ["epyc7", "epyc2"], "cmd": "ot-run --hosts epyc13 -- bash p.sh"}
    assert Q.pick_host(c, call, need_rt=("/rt/cand",))["host"] == "epyc2"


def test_transport_failure_is_retried_once_on_the_home_host(tmp_path, monkeypatch):
    calls = []

    def runner(c, rt, work, timeout, ref=""):
        calls.append(Path(rt).name)
        if len([x for x in calls if x == "cand"]) == 1 and Path(rt).name == "cand":
            return {"status": "INFRA", "detail": "transport failed (rc 255): kex_exchange_identification"}
        return {"status": "PASS", "rc": 0, "fails": {}, "warns": {}}
    monkeypatch.setattr(Q, "run_die", runner)
    monkeypatch.setattr(Q.time, "sleep", lambda s: None)
    monkeypatch.setattr(Q, "clean_remote", lambda host, wd: None)
    suite = tmp_path / "s.json"
    suite.write_text(json.dumps({"id": "t", "checks": [{"id": "PRE:x", "kind": "die", "die": "x", "host": "epyc13", "timeout_s": 10, "cmd": "true"}]}))
    (tmp_path / "cand").mkdir(); (tmp_path / "ref").mkdir()
    q = Q.qualify(tmp_path / "cand", tmp_path / "ref", suite, work=tmp_path / "w", self_check=False)
    assert q["verdict"] == "GREEN" and q["checks"][0].get("retried_transport") is True


def test_command_checks_pinned_to_epyc13_can_move():
    c = {x["id"]: x for x in Q.load_suite()["checks"]}["KITRTL:qwen_compute:glue"]
    assert "ot-run --crit --priority plan" in c["cmd"] and c["alt_hosts"] and "epyc13" not in c["alt_hosts"]
