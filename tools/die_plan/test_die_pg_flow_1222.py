"""DIE-PG-FLOW 12-22: a planted kit with the capc5r islands (the real lepw_mus_base PG result: 62 die obligations, 8 of them untied) ends ROUTED (PASS-WITH-DIE-OBLIGATION) with no hand
step; dropping the receipt, the evidence or the binding files keeps it NOT-ROUTED.  The DEF + pic2.py step is replaced by a writer that installs the real file-derived evidence."""
import copy
import hashlib
import json
import os
import re
import shutil
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import die_pg_flow as DPF  # noqa: E402
import pg_connectivity as PGC  # noqa: E402

DATA = HERE / "testdata" / "pg_supply_join"
REAL_RECEIPT = HERE.parents[1] / "physical" / "die_plan" / "supply_join" / "ot_s81sl_capc5r.json"
MASTER = "ot_s81sl_capc5r"
LEF = b"MACRO ot_s81sl_capc5r\nEND LIBRARY\n"


@pytest.fixture(autouse=True)
def _env(monkeypatch, tmp_path):
    monkeypatch.setattr(PGC, "__file__", str(tmp_path / "norepo" / "a" / "pg_connectivity.py"))        # load_receipts must not see this repo's own physical/die_plan/supply_join (rt ships none)
    for k in ("OT_PG_SUPPLY_JOIN", "OT_PG_DIE_OBLIGATION"):
        monkeypatch.delenv(k, raising=False)


def base_result():
    return json.loads((DATA / "lepw_mus_base_pg_connectivity.json").read_text())


def repo_receipts(tmp_path, bound_to=LEF):
    d = tmp_path / "repo_receipts"
    d.mkdir(exist_ok=True)
    r = json.loads(REAL_RECEIPT.read_text())
    r["lef_sha256"] = hashlib.sha256(bound_to).hexdigest()           # the real receipt is bound to the real LEF; the planted kit has a synthetic one
    (d / "ot_s81sl_capc5r.json").write_text(json.dumps(r))
    return d


def planted_kit(tmp_path, binding=True):
    k = tmp_path / "kit"
    (k / "macros").mkdir(parents=True)
    (k / "macros" / f"{MASTER}.lef").write_bytes(LEF)
    if binding:
        (k / "kit_plan.json").write_text("{}")
        (k / "kit_env_provenance.json").write_text("{}")
    return k


def real_writer(res, kit, odb):
    """stands for DEF + pic2.py: installs the real file-derived evidence of this block"""
    return DPF.install_evidence(kit, DATA / "lepw_mus_base_pg_die_obligation.json")


def flow(tmp_path, kit, writer=real_writer, receipts=None, res=None):
    return DPF.ensure_die_pg(res or base_result(), kit, str(tmp_path / "6_final.odb"), "img", repo_receipts=receipts if receipts is not None else repo_receipts(tmp_path), writer=writer)


def test_the_base_result_is_a_die_obligations_only_failure():
    r = base_result()
    assert DPF.is_die_only(r) and r["verdict"] == "FAIL" and len(r["die_obligations"]) == 62


def test_a_planted_kit_ends_routed_with_no_hand_step(tmp_path):
    k = planted_kit(tmp_path)
    out = flow(tmp_path, k)
    assert out["verdict"] == PGC.PASS_DIE and out["reason"] is None
    assert sorted((j["net"], j["boxes"]) for j in out["die_obligation_joined"]) == [("VDD", 31), ("VSS", 31)]
    assert (k / PGC.OBLIGATION_NAME).is_file() and (k / "supply_join" / "ot_s81sl_capc5r.json").is_file()      # the flow wrote both
    assert any("staged supply_join" in n for n in out["die_pg_flow"]) and any("wrote pg_die_obligation.json" in n for n in out["die_pg_flow"])


def test_dropping_the_receipt_keeps_it_not_routed_and_writes_no_evidence(tmp_path):
    k = planted_kit(tmp_path)
    empty = tmp_path / "no_receipts"
    empty.mkdir()
    out = flow(tmp_path, k, receipts=empty)
    assert out["verdict"] == "FAIL" and "no supply-join receipt for ot_s81sl_capc5r" in out["die_pg_flow"][-1]
    assert not (k / PGC.OBLIGATION_NAME).exists()                                                    # nothing written without the receipt


def test_the_receipt_for_another_lef_does_not_pass(tmp_path):
    k = planted_kit(tmp_path)
    out = flow(tmp_path, k, receipts=repo_receipts(tmp_path, bound_to=b"another LEF"))
    assert out["verdict"] == "FAIL" and "8 box(es) not TIED" in out["reason"]


def test_missing_binding_files_stop_the_flow_before_anything_is_written(tmp_path):
    k = planted_kit(tmp_path, binding=False)
    called = []
    out = flow(tmp_path, k, writer=lambda *a: called.append(a) or (True, ""))
    assert out["verdict"] == "FAIL" and "kit binding file(s) missing" in out["die_pg_flow"][0] and "kit_plan.json" in out["die_pg_flow"][0]
    assert not called and not (k / "supply_join").exists() and not (k / PGC.OBLIGATION_NAME).exists()
    (k / "kit_plan.json").write_text("{}")
    out = flow(tmp_path, k, writer=lambda *a: called.append(a) or (True, ""))
    assert "kit_env_provenance.json" in out["die_pg_flow"][0] and not called                       # each file is required


def test_an_empty_stored_binding_is_named_not_judged(tmp_path):
    k = planted_kit(tmp_path)
    res = base_result()
    res["die_obligation_binding"] = dict(res["die_obligation_binding"], plan_sha256={})
    out = flow(tmp_path, k, res=res)
    assert out["verdict"] == "FAIL" and "EMPTY plan binding" in out["die_pg_flow"][0] and not (k / PGC.OBLIGATION_NAME).exists()


def test_existing_evidence_is_never_overwritten_and_the_writer_is_not_called(tmp_path):
    k = planted_kit(tmp_path)
    (k / PGC.OBLIGATION_NAME).write_text((DATA / "lepw_mus_base_pg_die_obligation.json").read_text())
    before = (k / PGC.OBLIGATION_NAME).read_bytes()
    called = []
    out = flow(tmp_path, k, writer=lambda *a: called.append(a) or (True, ""))
    assert out["verdict"] == PGC.PASS_DIE and not called and (k / PGC.OBLIGATION_NAME).read_bytes() == before
    ok, why = DPF.install_evidence(k, DATA / "lepw_mus_base_pg_die_obligation.json")
    assert not ok and "already exists" in why


def test_a_kit_receipt_that_differs_from_the_repos_is_kept(tmp_path):
    k = planted_kit(tmp_path)
    (k / "supply_join").mkdir()
    own = json.loads((repo_receipts(tmp_path) / "ot_s81sl_capc5r.json").read_text())
    own["lef_sha256"] = hashlib.sha256(b"x").hexdigest()
    (k / "supply_join" / "ot_s81sl_capc5r.json").write_text(json.dumps(own))
    before = (k / "supply_join" / "ot_s81sl_capc5r.json").read_bytes()
    out = flow(tmp_path, k)
    assert (k / "supply_join" / "ot_s81sl_capc5r.json").read_bytes() == before and any("differ from the shipped ones" in n for n in out["die_pg_flow"])


def test_a_failing_or_raising_writer_leaves_the_record_not_routed(tmp_path):
    k = planted_kit(tmp_path)
    out = flow(tmp_path, k, writer=lambda *a: (False, "docker down"))
    assert out["verdict"] == "FAIL" and out["die_pg_flow"][-1] == "die evidence not written: docker down"
    out = flow(tmp_path, k, writer=lambda *a: 1 / 0)
    assert out["verdict"] == "FAIL" and "ZeroDivisionError" in out["die_pg_flow"][-1]


def test_bad_evidence_is_judged_by_the_existing_judge_not_trusted(tmp_path):
    k = planted_kit(tmp_path)
    bad = json.loads((DATA / "lepw_mus_base_pg_die_obligation.json").read_text())
    bad["record_odb_sha256"] = "0" * 64                                                              # evidence for another database
    p = tmp_path / "bad.json"
    p.write_text(json.dumps(bad))
    out = flow(tmp_path, k, writer=lambda res, kit, odb: DPF.install_evidence(kit, p))
    assert out["verdict"] == "FAIL" and "another database" in out["reason"]


def test_results_that_are_not_die_obligation_only_are_returned_untouched(tmp_path):
    k = planted_kit(tmp_path)
    for res in (dict(verdict="PASS"), dict(base_result(), die_obligation_only=False), dict(base_result(), verdict="NOT RUN"), dict(base_result(), die_obligations=[])):
        assert DPF.ensure_die_pg(res, k, "x", "img", writer=lambda *a: 1 / 0) is res
    assert DPF.ensure_die_pg(base_result(), None, "x", "img") is not None
    r = base_result()
    assert DPF.ensure_die_pg(r, str(tmp_path / "nokit"), "x", "img") is r



def test_bad_evidence_this_run_wrote_is_deleted_and_never_kept(tmp_path):
    k = planted_kit(tmp_path)
    out = flow(tmp_path, k, writer=lambda res, kit, odb: DPF.install_evidence(kit, tmp_path / "bad.json") if (tmp_path / "bad.json").write_text(
        json.dumps(dict(json.loads((DATA / "lepw_mus_base_pg_die_obligation.json").read_text()), record_odb_sha256="0" * 64))) else (False, ""))
    assert out["verdict"] == "FAIL" and "another database" in out["reason"]
    assert not (k / PGC.OBLIGATION_NAME).exists() and any("deleted" in n for n in out["die_pg_flow"])        # a later run starts clean, not on false evidence


def test_evidence_of_a_superseded_database_is_moved_aside_and_rewritten(tmp_path):
    k = planted_kit(tmp_path)
    old = json.loads((DATA / "lepw_mus_base_pg_die_obligation.json").read_text())
    (k / PGC.OBLIGATION_NAME).write_text(json.dumps(dict(old, record_odb_sha256="1" * 64)))
    called = []
    out = flow(tmp_path, k, writer=lambda res, kit, odb: called.append(1) or real_writer(res, kit, odb))
    assert called == [1] and out["verdict"] == PGC.PASS_DIE and list(k.glob(PGC.OBLIGATION_NAME + ".stale-*")) and any("not this one" in n for n in out["die_pg_flow"])


def test_a_blocking_defect_beside_the_die_obligations_is_not_a_die_only_result(tmp_path):
    k = planted_kit(tmp_path)
    for extra in (dict(blocking=True), dict(blocking_defects=["open pin"])):
        res = dict(base_result(), **extra)
        assert not DPF.is_die_only(res)
        assert DPF.ensure_die_pg(res, k, "x", "img", writer=lambda *a: 1 / 0) is res


def test_a_read_only_kit_leaves_the_measured_result_not_a_crash(tmp_path):
    k = planted_kit(tmp_path)
    (k / "kit_plan.json").chmod(0o444)
    k.chmod(0o555)
    try:
        out = flow(tmp_path, k, receipts=repo_receipts(tmp_path))
    finally:
        k.chmod(0o755)
    assert out["verdict"] == "FAIL" and "die PG flow failed before judging" in out["die_pg_flow"][0] and out["die_obligations"]


def test_two_runs_do_not_write_the_evidence_at_once(tmp_path):
    import fcntl
    k = planted_kit(tmp_path)
    lock = open(k / ".die_pg_flow.lock", "a")
    fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    src = (HERE / "die_pg_flow.py").read_text()
    assert "fcntl.flock(lock, fcntl.LOCK_EX)" in src                                                 # the second run waits on this lock (a blocking wait cannot be tested without a thread)
    lock.close()


# ---- the real shipped receipt and where it is staged FROM
def test_the_shipped_receipt_equals_the_physical_one_and_is_staged_from_the_tool_dir(tmp_path):
    shipped = HERE / "supply_join" / "ot_s81sl_capc5r.json"
    assert shipped.read_bytes() == REAL_RECEIPT.read_bytes()                                         # tools/ ships it (rt's sparse cone has no physical/)
    k = tmp_path / "kit"
    k.mkdir()
    copied, kept = DPF.stage_receipts(k)
    assert "ot_s81sl_capc5r.json" in copied and not kept and (k / "supply_join" / "ot_s81sl_capc5r.json").read_bytes() == shipped.read_bytes()
    assert DPF.stage_receipts(k) == ([], [])                                                         # idempotent


def test_the_flow_runs_from_a_staged_kit_copy_with_no_physical_dir_and_no_checkout(tmp_path, monkeypatch):
    """the layout stage 1 really runs in: a flat copy of the signoff bundle in the kit (no tools tree, no physical/) and rt/current's sparse tools tree"""
    import signoff as S
    staged = tmp_path / "staged"
    staged.mkdir(parents=True)
    names = set(S.SIGNOFF_BUNDLE) | set(S.OPTIONAL_SIGNOFF_BUNDLE)
    for n in names:
        if (HERE / n).is_file():
            shutil.copy2(HERE / n, staged / n)
    assert {"die_pg_flow.py", "pic2.py", "die_pg_stack14.py", "pg_connectivity.py"} <= {p.name for p in staged.iterdir()}          # the bundle ships what pic2 imports
    rt = tmp_path / "rt" / "current" / "tools" / "die_plan" / "supply_join"
    rt.mkdir(parents=True)
    r = json.loads(REAL_RECEIPT.read_text())
    r["lef_sha256"] = hashlib.sha256(LEF).hexdigest()
    (rt / "ot_s81sl_capc5r.json").write_text(json.dumps(r))
    monkeypatch.setenv("OT_RT_CURRENT", str(tmp_path / "rt" / "current"))
    (tmp_path / "k2").mkdir()
    kit = planted_kit(tmp_path / "k2")
    # run the module FROM the staged dir, in a fresh interpreter: its HERE is the kit's flat copy, there is no physical/ two levels up
    code = ("import json, sys; sys.path.insert(0, %r); import die_pg_flow as D, pg_connectivity as P; "
            "res = json.load(open(%r)); res = D.ensure_die_pg(res, %r, '/x', 'img', writer=lambda r, k, o: D.install_evidence(k, %r)); print(res['verdict'], '|'.join(res['die_pg_flow']))"
            % (str(staged), str(DATA / "lepw_mus_base_pg_connectivity.json"), str(kit), str(DATA / "lepw_mus_base_pg_die_obligation.json")))
    import subprocess
    out = subprocess.run([sys.executable, "-I", "-c", code], capture_output=True, text=True, env=dict(os.environ, OT_RT_CURRENT=str(tmp_path / "rt" / "current")))
    assert out.returncode == 0, out.stderr[-400:]
    assert out.stdout.startswith(PGC.PASS_DIE) and "staged supply_join" in out.stdout, out.stdout          # ROUTED with no hand step in the real layout
    assert (kit / "supply_join" / "ot_s81sl_capc5r.json").is_file()


def test_without_any_receipt_source_the_staged_layout_says_where_it_looked(tmp_path, monkeypatch):
    monkeypatch.setenv("OT_RT_CURRENT", str(tmp_path / "no_rt"))
    monkeypatch.setattr(DPF, "HERE", tmp_path / "flat")
    k = planted_kit(tmp_path)
    out = DPF.ensure_die_pg(base_result(), k, "x", "img", writer=lambda *a: 1 / 0)
    assert out["verdict"] == "FAIL" and "no supply-join receipt for ot_s81sl_capc5r (looked in" in out["die_pg_flow"][-1] and "no_rt" in out["die_pg_flow"][-1]


# ---- the DEF step: a cut-short DEF never becomes evidence
def fake_docker(def_text, done="WDEF_DONE comps 3 nets 2 snets 0", rc=0, write=True):
    def runner(cmd, **kw):
        work = Path(cmd[cmd.index("-v", cmd.index("-v") + 1) + 1].split(":")[0])
        if write:
            (work / "base.def").write_text(def_text)
        return type("R", (), dict(returncode=rc, stdout=done + "\n", stderr=""))()
    return runner


GOOD_DEF = "VERSION 5.8 ;\nDESIGN d ;\nCOMPONENTS 3 ;\n- a b + PLACED ( 0 0 ) N ;\n- c d + PLACED ( 0 0 ) N ;\n- e f + PLACED ( 0 0 ) N ;\nEND COMPONENTS\nNETS 2 ;\n- n1 ;\n- n2 ;\nEND NETS\nEND DESIGN\n"


def odb_file(tmp_path, data=b"odb"):
    p = tmp_path / "6_final.odb"
    p.write_bytes(data)
    return p


def test_write_def_accepts_only_a_complete_def(tmp_path):
    odb = odb_file(tmp_path)
    w = lambda name, **kw: DPF.write_def(odb, tmp_path / name, "img", "docker", fake_docker(**kw))
    assert w("ok", def_text=GOOD_DEF) == (True, "")
    ok, why = w("cut", def_text=GOOD_DEF[:GOOD_DEF.index("END NETS")])
    assert not ok and "END DESIGN" in why                                                            # rc 0, file exists, cut short: refused
    ok, why = w("empty", def_text="")
    assert not ok and "bytes" in why
    ok, why = w("fewer", def_text=GOOD_DEF.replace("COMPONENTS 3 ;", "COMPONENTS 2 ;"))
    assert not ok and "header says 2 components" in why
    ok, why = w("nets", def_text=GOOD_DEF.replace("NETS 2 ;", "NETS 9 ;"))
    assert not ok and "9 nets" in why
    ok, why = w("nomarker", def_text=GOOD_DEF, done="")
    assert not ok and "done marker" in why
    ok, why = w("norc", def_text=GOOD_DEF, rc=3)
    assert not ok and "rc 3" in why
    ok, why = w("nofile", def_text=GOOD_DEF, write=False)
    assert not ok and "no DEF" in why


def test_write_def_command_reads_the_database_read_only_and_survives_a_multi_word_docker_and_a_symlink(tmp_path):
    odb = odb_file(tmp_path)
    link = tmp_path / "link.odb"
    link.symlink_to(odb)
    seen = []

    def runner(cmd, **kw):
        seen.append(cmd)
        (tmp_path / "w" / "base.def").write_text(GOOD_DEF)
        return type("R", (), dict(returncode=0, stdout="WDEF_DONE comps 3 nets 2 snets 0\n", stderr=""))()
    (tmp_path / "w").mkdir()
    assert DPF.write_def(link, tmp_path / "w", "img", "sudo -n docker", runner) == (True, "")
    cmd = seen[0]
    assert cmd[:5] == ["sudo", "-n", "docker", "run", "--rm"] and "%s:/in:ro" % (tmp_path / "w" / "in") in cmd and "%s:/pg" % (tmp_path / "w") in cmd
    assert (tmp_path / "w" / "in" / "base.odb").read_bytes() == b"odb" and not (tmp_path / "w" / "in" / "base.odb").is_symlink()          # the real file, not the link
    assert "write_def /pg/base.def" in (tmp_path / "w" / "wdef.tcl").read_text() and "WDEF_DONE comps" in (tmp_path / "w" / "wdef.tcl").read_text()


def pic2_kit(tmp_path):
    k = planted_kit(tmp_path)
    (k / "stack13.lef").write_text("")
    (k / "freeze.json").write_text(json.dumps(dict(type="dsdv_slice_x")))
    return k


def pic2_runner(ev_over=None, rc=0, write=True, def_text=GOOD_DEF):
    ev = json.loads((DATA / "lepw_mus_base_pg_die_obligation.json").read_text())
    ev.setdefault("def_stats", {"seg": 5, "via": 5, "srect": 5})
    ev.update(ev_over or {})
    seen = []

    def fake(cmd, **kw):
        seen.append(cmd)
        if cmd[0] == "docker":
            work = Path(cmd[cmd.index("-v", cmd.index("-v") + 1) + 1].split(":")[0])
            (work / "base.def").write_text(def_text)
            return type("R", (), dict(returncode=0, stdout="WDEF_DONE comps 3 nets 2 snets 0\n", stderr=""))()
        if write:
            Path(cmd[-1]).write_text(json.dumps(ev))
        return type("R", (), dict(returncode=rc, stdout="", stderr="boom"))()
    fake.seen = seen
    return fake


def run_real(tmp_path, runner, res=None, data=b"odb", sha="auto"):
    k = pic2_kit(tmp_path)
    odb = odb_file(tmp_path, data)
    r = dict(res or base_result(), odb_sha256=hashlib.sha256(data).hexdigest() if sha == "auto" else sha)
    return k, DPF.run_pic2(r, k, odb, "img", "docker", runner)


def test_run_pic2_builds_the_recipe_command_checks_everything_and_installs(tmp_path):
    fake = pic2_runner(ev_over=dict(record_odb_sha256=hashlib.sha256(b"odb").hexdigest()))
    k, (ok, why) = run_real(tmp_path, fake)
    assert ok, why
    py = [c for c in fake.seen if c[0] != "docker"][0]
    assert py[1:3] == ["-I", str(DPF.PIC2)] and py[4] == str(k / "stack13.lef") and py[5] == str(k / "macros") and py[7] == str(k / "kit_plan.json") and py[8] == "dsdv_slice_x" and py[9] == str(DPF.HERE)
    assert (k / PGC.OBLIGATION_NAME).is_file() and not list(k.glob("dpgflow.*")) and not list(k.glob("*.tmp.*"))


@pytest.mark.parametrize("name,kw,msg", [
    ("pic2 rc", dict(rc=1), "pic2 failed (rc 1)"),
    ("no output", dict(write=False), "pic2 wrote no evidence"),
    ("other db", dict(ev_over=dict(record_odb_sha256="0" * 64)), "does not name the judged database"),
    ("no db named", dict(ev_over=dict(record_odb_sha256=None)), "does not name the judged database"),
    ("no routing read", dict(ev_over=dict(record_odb_sha256=hashlib.sha256(b"odb").hexdigest(), def_stats={"seg": 0, "via": 0, "srect": 0})), "read no routing"),
    ("cut DEF", dict(def_text=GOOD_DEF[:GOOD_DEF.index("END NETS")]), "END DESIGN"),
])
def test_run_pic2_refuses_and_keeps_no_evidence(tmp_path, name, kw, msg):
    kw = dict(kw)
    kw.setdefault("ev_over", dict(record_odb_sha256=hashlib.sha256(b"odb").hexdigest()))
    k, (ok, why) = run_real(tmp_path, pic2_runner(**kw))
    assert not ok and msg in why, (name, why)
    assert not (k / PGC.OBLIGATION_NAME).exists() and not list(k.glob("dpgflow.*"))


def test_run_pic2_binds_the_evidence_to_the_database(tmp_path):
    k, (ok, why) = run_real(tmp_path, pic2_runner(), sha=None)
    assert not ok and "no database sha256" in why
    k, (ok, why) = run_real(tmp_path / "b", pic2_runner(), sha="a" * 64) if (tmp_path / "b").mkdir() is None else (None, (0, 0))
    assert not ok and "not the one the PG result judged" in why                                     # the database on disk is not the judged one


def test_run_pic2_pins_the_pic2_sha_at_run_time(tmp_path, monkeypatch):
    monkeypatch.setattr(DPF, "PIC2_SHA256", "0" * 64)
    k, (ok, why) = run_real(tmp_path, pic2_runner(ev_over=dict(record_odb_sha256=hashlib.sha256(b"odb").hexdigest())))
    assert not ok and "not the reviewed file" in why


def test_pic2_is_the_reviewed_file():
    assert hashlib.sha256(DPF.PIC2.read_bytes()).hexdigest() == DPF.PIC2_SHA256 and DPF.PIC2_SHA256.startswith("fcebb1304a40")


def test_signoff_runs_the_flow_after_the_pg_check_and_ships_the_modules():
    import signoff as S
    src = (HERE / "signoff.py").read_text()
    assert "result = DPF.ensure_die_pg(result, disc.get(\"kit\"), disc.get(\"odb\"), image, docker)" in src
    assert "with rt_tree_env(rt_tree_of(__file__)):" in src
    assert {"die_pg_flow.py", "pic2.py", "die_pg_stack14.py"} <= set(S.OPTIONAL_SIGNOFF_BUNDLE)


def test_obligations_that_name_no_macro_are_not_treated_as_covered(tmp_path):
    k = planted_kit(tmp_path)
    res = base_result()
    for o in res["die_obligations"]:
        o["macro_instances"] = []
    out = flow(tmp_path, k, res=res, writer=lambda *a: 1 / 0)
    assert "no macro instance named" in out["die_pg_flow"][-1] and not (k / PGC.OBLIGATION_NAME).exists()


def test_a_def_without_its_headers_is_refused(tmp_path):
    odb = odb_file(tmp_path)
    txt = GOOD_DEF.replace("COMPONENTS 3 ;", "COMPONENTS_X").replace("NETS 2 ;", "NETS_X")
    ok, why = DPF.write_def(odb, tmp_path / "nh", "img", "docker", fake_docker(txt))
    assert not ok and "no COMPONENTS / NETS header" in why


def test_the_first_receipt_source_wins_and_the_tool_dir_is_a_source(tmp_path, monkeypatch):
    flat = tmp_path / "flat"
    (flat / "supply_join").mkdir(parents=True)
    rt = tmp_path / "rt" / "tools" / "die_plan" / "supply_join"
    rt.mkdir(parents=True)
    (flat / "supply_join" / "r.json").write_text('{"from": "tool dir"}')
    (rt / "r.json").write_text('{"from": "rt"}')
    (rt / "only_rt.json").write_text('{"from": "rt only"}')
    monkeypatch.setattr(DPF, "HERE", flat)
    monkeypatch.setenv("OT_RT_CURRENT", str(tmp_path / "rt"))
    k = tmp_path / "kit"
    k.mkdir()
    copied, kept = DPF.stage_receipts(k)
    assert sorted(copied) == ["only_rt.json", "r.json"] and not kept
    assert json.loads((k / "supply_join" / "r.json").read_text()) == {"from": "tool dir"}            # the first source of a name wins
    assert json.loads((k / "supply_join" / "only_rt.json").read_text()) == {"from": "rt only"}


def test_run_pg_connectivity_really_calls_the_flow_on_a_fresh_result_and_not_on_a_stale_one(tmp_path, monkeypatch):
    import signoff as S
    calls = []
    fresh = dict(base_result(), tcl_sha256=S.PG_CONNECTIVITY_TCL_SHA256)
    monkeypatch.setattr(PGC, "run", lambda *a, **k: dict(fresh))
    monkeypatch.setattr(DPF, "ensure_die_pg", lambda res, kit, odb, image, docker="docker": calls.append((kit, odb, image, docker)) or dict(res, verdict="MARK"))
    disc = {"odb": "/x/6_final.odb", "base": "b", "kit": "/k"}
    out = S.run_pg_connectivity(disc, tmp_path, "IMG", "dk")
    assert calls == [("/k", "/x/6_final.odb", "IMG", "dk")] and out["verdict"] == "MARK"          # the flow's answer is the record's PG result
    calls.clear()
    monkeypatch.setattr(PGC, "run", lambda *a, **k: dict(fresh, tcl_sha256="0" * 64))
    out = S.run_pg_connectivity(disc, tmp_path, "IMG", "dk")
    assert calls == [] and out.get("stale_extractor")                                                 # a stale extractor never reaches the flow


# ================= round 3 (REVIEW-DELTA-626-629-632): the net count, the real tool, the 14 survivors
SHA_ODB = hashlib.sha256(b"odb").hexdigest()


def test_the_tcl_counts_signal_and_special_nets_apart_and_prints_its_marker_after_the_write():
    t = DPF.WDEF_TCL
    lines = t.splitlines()
    assert "isSpecial" in t and "getInsts" in t and "snets" in t and "[llength [$b getNets]]" not in t        # not the 42 of the real tool (VDD / VSS counted)
    assert next(i for i, ln in enumerate(lines) if ln.startswith("write_def")) < next(i for i, ln in enumerate(lines) if "WDEF_DONE" in ln)   # a write that died prints no marker


SPECIAL_DEF = GOOD_DEF.replace("NETS 2 ;", "SPECIALNETS 1 ;\n- VDD + USE POWER ;\nEND SPECIALNETS\nNETS 2 ;")


def test_the_special_nets_header_is_checked_apart_from_the_signal_nets(tmp_path):
    odb = odb_file(tmp_path)
    w = lambda name, text, done: DPF.write_def(odb, tmp_path / name, "img", "docker", fake_docker(text, done=done))
    assert w("ok", SPECIAL_DEF, "WDEF_DONE comps 3 nets 2 snets 1") == (True, "")
    ok, why = w("fewer", SPECIAL_DEF, "WDEF_DONE comps 3 nets 2 snets 2")
    assert not ok and "1 special nets" in why and "2 special nets" not in why.split("database has")[0]
    ok, why = w("none", GOOD_DEF, "WDEF_DONE comps 3 nets 2 snets 1")                                    # the database has a special net, the DEF has no section
    assert not ok and "0 special nets" in why
    ok, why = w("old", SPECIAL_DEF, "WDEF_DONE comps 3 nets 3")                                          # the old marker (all nets, no snets) is no marker
    assert not ok and "done marker" in why
    assert DPF.def_complete(tmp_path / "ok" / "base.def", 3, 2, 1) == (True, "")


def test_end_design_must_be_the_end_of_the_file_not_anywhere_in_the_tail(tmp_path):
    odb = odb_file(tmp_path)
    ok, why = DPF.write_def(odb, tmp_path / "t", "img", "docker", fake_docker(GOOD_DEF + "VIAS 1 ;\n- v ;\n"))        # END DESIGN is followed by more text
    assert not ok and "END DESIGN" in why
    assert DPF.write_def(odb, tmp_path / "t2", "img", "docker", fake_docker(GOOD_DEF.rstrip("\n") + "\n\n  \n")) == (True, "")                  # trailing blanks are fine


def test_write_def_never_reads_a_database_left_in_the_work_dir(tmp_path):
    odb = odb_file(tmp_path, b"the judged database")
    w = tmp_path / "w"
    (w / "in").mkdir(parents=True)
    (w / "in" / "base.odb").write_bytes(b"something else left here")
    assert DPF.write_def(odb, w, "img", "docker", fake_docker(GOOD_DEF)) == (True, "")
    assert (w / "in" / "base.odb").read_bytes() == b"the judged database"


def test_the_record_handed_to_pic2_carries_the_database_sha(tmp_path):
    seen = {}
    base = pic2_runner(ev_over=dict(record_odb_sha256=SHA_ODB))

    def fake(cmd, **kw):
        if cmd[0] != "docker":
            seen["rec"] = json.loads(Path(cmd[6]).read_text())
        return base(cmd, **kw)
    k, (ok, why) = run_real(tmp_path, fake)
    assert ok, why
    assert seen["rec"]["checks"]["pg_connectivity"]["odb_sha256"] == SHA_ODB and seen["rec"]["checks"]["pg_connectivity"]["die_obligations"]


def test_a_kit_naming_no_block_type_never_reaches_docker(tmp_path):
    fake = pic2_runner(ev_over=dict(record_odb_sha256=SHA_ODB))
    k = pic2_kit(tmp_path)
    (k / "freeze.json").write_text(json.dumps({}))
    odb = odb_file(tmp_path)
    ok, why = DPF.run_pic2(dict(base_result(), odb_sha256=SHA_ODB), k, odb, "img", "docker", fake)
    assert not ok and "no block type" in why and fake.seen == []


@pytest.mark.parametrize("gone", ["stack13.lef", "macros", "pic2.py", "die_pg_stack14.py"])
def test_a_missing_kit_input_is_named_and_docker_is_not_called(tmp_path, monkeypatch, gone):
    fake = pic2_runner(ev_over=dict(record_odb_sha256=SHA_ODB))
    k = pic2_kit(tmp_path)
    if gone in ("stack13.lef", "macros"):
        (k / gone).unlink() if (k / gone).is_file() else shutil.rmtree(k / gone)
    elif gone == "pic2.py":
        monkeypatch.setattr(DPF, "PIC2", tmp_path / "no_pic2.py")
    else:
        monkeypatch.setattr(DPF, "HERE", tmp_path / "flat")                                            # a tool dir without die_pg_stack14.py
        (tmp_path / "flat").mkdir()
    odb = odb_file(tmp_path)
    ok, why = DPF.run_pic2(dict(base_result(), odb_sha256=SHA_ODB), k, odb, "img", "docker", fake)
    assert not ok and why.startswith("missing ") and fake.seen == []


def test_unreadable_pic2_evidence_is_never_installed(tmp_path):
    base = pic2_runner(ev_over=dict(record_odb_sha256=SHA_ODB))

    def fake(cmd, **kw):
        r = base(cmd, **kw)
        if cmd[0] != "docker":
            Path(cmd[-1]).write_text("{not json")
        return r
    k, (ok, why) = run_real(tmp_path, fake)
    assert not ok and "not readable JSON" in why and not (k / PGC.OBLIGATION_NAME).exists()


def test_the_install_is_atomic_a_failed_copy_leaves_no_target(tmp_path, monkeypatch):
    k = tmp_path / "k"
    k.mkdir()
    src = tmp_path / "ev.json"
    src.write_text("x" * 1000)

    def half(s, d):
        Path(d).write_text("x" * 10)
        raise OSError("disk full")
    monkeypatch.setattr(DPF.shutil, "copyfile", half)
    with pytest.raises(OSError):
        DPF.install_evidence(k, src)
    assert not (k / PGC.OBLIGATION_NAME).exists() and not list(k.glob("*.tmp.*"))                         # nothing half-written is ever the evidence
    monkeypatch.undo()
    assert DPF.install_evidence(k, src) == (True, "") and (k / PGC.OBLIGATION_NAME).read_text() == "x" * 1000
    assert DPF.install_evidence(k, src)[0] is False                                                       # never over an existing file


def test_hand_placed_evidence_that_fails_the_judge_is_not_deleted(tmp_path):
    k = planted_kit(tmp_path)
    ev = json.loads((DATA / "lepw_mus_base_pg_die_obligation.json").read_text())
    ev["record_odb_sha256"] = base_result()["odb_sha256"]
    ev.pop("schema")
    (k / PGC.OBLIGATION_NAME).write_text(json.dumps(ev))                                                  # names this database but has no schema: the judge fails it
    ran = []
    out = flow(tmp_path, k, writer=lambda *a: ran.append(1) or (False, "must not run"))
    assert not ran and out["verdict"] != PGC.PASS_DIE and (k / PGC.OBLIGATION_NAME).is_file()             # this run wrote nothing, so it deletes nothing


def test_an_existing_stale_aside_file_is_never_overwritten(tmp_path):
    k = planted_kit(tmp_path)
    ev = json.loads((DATA / "lepw_mus_base_pg_die_obligation.json").read_text())
    (k / PGC.OBLIGATION_NAME).write_text(json.dumps(dict(ev, record_odb_sha256="f" * 64)))
    aside = k / (PGC.OBLIGATION_NAME + ".stale-ffffffff")
    aside.write_text("THE FIRST STALE EVIDENCE")
    flow(tmp_path, k, writer=lambda *a: (False, "x"))
    assert aside.read_text() == "THE FIRST STALE EVIDENCE"


def test_the_environment_evidence_path_is_the_one_checked_and_judged(tmp_path, monkeypatch):
    k = planted_kit(tmp_path)
    mine = tmp_path / "elsewhere.json"
    mine.write_text((DATA / "lepw_mus_base_pg_die_obligation.json").read_text())
    monkeypatch.setenv("OT_PG_DIE_OBLIGATION", str(mine))
    assert DPF.evidence_path(k) == str(mine)
    ran = []
    out = flow(tmp_path, k, writer=lambda *a: ran.append(1) or (False, "must not run"))
    assert not ran and out["verdict"] == PGC.PASS_DIE                                                     # the evidence named by the environment was found: nothing is written
    monkeypatch.delenv("OT_PG_DIE_OBLIGATION")
    assert DPF.evidence_path(k) == str(k / PGC.OBLIGATION_NAME)


def test_two_processes_never_write_the_evidence_at_once(tmp_path):
    """a REAL lock test: this process holds the kit lock; a second interpreter running the flow must wait for it"""
    import fcntl
    import subprocess
    import time
    k = planted_kit(tmp_path)
    marker = tmp_path / "writer_ran"
    code = ("import json, sys; sys.path.insert(0, %r); import die_pg_flow as D; res = json.load(open(%r)); "
            "D.ensure_die_pg(res, %r, '/x', 'img', repo_receipts=%r, writer=lambda r, k, o: (open(%r, 'w').write('1'), (False, 'x'))[1])"
            % (str(HERE), str(DATA / "lepw_mus_base_pg_connectivity.json"), str(k), str(repo_receipts(tmp_path)), str(marker)))
    with open(k / ".die_pg_flow.lock", "a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        p = subprocess.Popen([sys.executable, "-I", "-c", code], stderr=subprocess.PIPE)
        time.sleep(2.0)
        assert p.poll() is None and not marker.exists()                                                  # blocked on the lock
        fcntl.flock(lock, fcntl.LOCK_UN)
    assert p.wait(timeout=60) == 0, p.stderr.read()[-300:]
    assert marker.exists()                                                                                # it ran as soon as the lock was free


def test_only_an_import_error_of_the_flow_module_leaves_the_result_alone(tmp_path, monkeypatch):
    import builtins
    import signoff as S
    fresh = dict(base_result(), tcl_sha256=S.PG_CONNECTIVITY_TCL_SHA256)
    monkeypatch.setattr(PGC, "run", lambda *a, **k: dict(fresh))
    real = builtins.__import__

    def fake_import(name, *a, **k):
        if name == "die_pg_flow":
            raise fake_import.exc
        return real(name, *a, **k)
    monkeypatch.setattr(builtins, "__import__", fake_import)
    disc = {"odb": "/x/6_final.odb", "base": "b", "kit": "/k"}
    fake_import.exc = ImportError("an older bundle")
    assert S.run_pg_connectivity(disc, tmp_path, "IMG", "dk")["verdict"] == "FAIL"                       # an older bundle: the measured result stays
    fake_import.exc = RuntimeError("module is broken")
    out = S.run_pg_connectivity(disc, tmp_path, "IMG", "dk")
    assert out["verdict"] == "NOT RUN" and "RuntimeError" in out["reason"]                               # anything else is an error, never a silent skip


def test_a_relative_work_dir_reaches_docker_as_an_absolute_mount(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    odb = odb_file(tmp_path)
    seen = []

    def runner(cmd, **kw):
        seen.append(cmd)
        (tmp_path / "rel" / "base.def").write_text(GOOD_DEF)
        return type("R", (), dict(returncode=0, stdout="WDEF_DONE comps 3 nets 2 snets 0\n", stderr=""))()
    assert DPF.write_def(odb, "rel", "img", "docker", runner) == (True, "")
    mounts = [seen[0][i + 1] for i, x in enumerate(seen[0]) if x == "-v"]
    assert all(m.startswith("/") for m in mounts), mounts                       # docker refuses a relative host path as a volume name


# ================= round 4 (REVIEW-PR629-R3): the NETS rule of the real DEF writer, the body count, six survivors
def test_the_tcl_counts_a_special_net_in_nets_only_with_a_non_special_instance_terminal():
    t = DPF.WDEF_TCL
    assert "getITerms" in t and "isSpecial" in t and "incr n; break" in t and "incr sn" in t
    assert "snets 2" not in t and "nets 2" not in t                                          # no hard-wired special count


def small_chunks_def():
    return ("VERSION 5.8 ;\nDESIGN d ;\nCOMPONENTS 4 ;\n" + "".join("- c%d m + PLACED ( 0 0 ) N ;\n" % i for i in range(4)) + "END COMPONENTS\n"
            "SPECIALNETS 2 ;\n- VDD + USE POWER\n  + ROUTED M9 40 ( 0 0 ) ( 5 * ) ;\n- VSS + USE GROUND\n  + ROUTED M9 40 ( 0 0 ) ( 5 * ) ;\nEND SPECIALNETS\n"
            "NETS 3 ;\n- VDD ( c0 VDD ) ;\n" + "".join("- n%d ( c0 Y ) ( c1 A )\n  + ROUTED M4 ( 0 0 ) ( 5 * ) ;\n" % i for i in range(2)) + "END NETS\nEND DESIGN\n").replace("\\\n", "\n")


@pytest.mark.parametrize("chunk", [1, 2, 3, 5, 7, 11, 13, 17, 29, 64, 1 << 20])
def test_the_body_statements_are_counted_exactly_whatever_the_chunk_boundaries(tmp_path, chunk):
    p = tmp_path / "x.def"
    p.write_text(small_chunks_def())
    assert [DPF._section_statements(p, s, chunk) for s in ("COMPONENTS", "SPECIALNETS", "NETS")] == [4, 2, 3]
    assert DPF._section_statements(p, "PINS", chunk) is None


def test_a_body_one_statement_short_of_its_header_or_a_half_special_body_is_refused(tmp_path):
    good = small_chunks_def()
    p = tmp_path / "g.def"
    p.write_text(good)
    assert DPF.def_complete(p, 4, 3, 2) == (True, "")
    for sec, stmt in (("COMPONENTS", "- c3 m + PLACED ( 0 0 ) N ;\n"), ("NETS", "- VDD ( c0 VDD ) ;\n"), ("SPECIALNETS", "- VSS + USE GROUND\n  + ROUTED M9 40 ( 0 0 ) ( 5 * ) ;\n")):
        q = tmp_path / ("short_%s.def" % sec)
        q.write_text(good.replace(stmt, "", 1))                                                # header untouched, one statement removed
        ok, why = DPF.def_complete(q, 4, 3, 2)
        assert not ok and "body holds" in why and sec in why, (sec, why)
    h = tmp_path / "half.def"
    h.write_text(good.replace("- VSS + USE GROUND\n  + ROUTED M9 40 ( 0 0 ) ( 5 * ) ;\n", ""))                    # half the SPECIALNETS body, END SPECIALNETS and the rest intact
    assert not DPF.def_complete(h, 4, 3, 2)[0]


def test_a_body_with_more_statements_than_its_header_is_refused_too(tmp_path):
    p = tmp_path / "more.def"
    p.write_text(small_chunks_def().replace("END COMPONENTS", "- c9 m + PLACED ( 0 0 ) N ;\nEND COMPONENTS"))
    assert not DPF.def_complete(p, 4, 3, 2)[0]


def test_the_def_handed_to_pic2_is_the_one_that_was_proven(tmp_path):
    seen = {}
    base = pic2_runner(ev_over=dict(record_odb_sha256=SHA_ODB))

    def fake(cmd, **kw):
        if cmd[0] != "docker":
            seen["cmd"] = cmd
            seen["def"] = Path(cmd[3]).read_text()
        return base(cmd, **kw)
    k, (ok, why) = run_real(tmp_path, fake)
    assert ok, why
    assert Path(seen["cmd"][3]).name == "base.def" and seen["def"] == GOOD_DEF and Path(seen["cmd"][3]).parent.parent == k      # the proven file, in the work dir inside the kit


def test_the_work_dir_is_inside_the_kit_and_the_docker_command_has_the_memory_cap_and_the_calling_user(tmp_path):
    k = pic2_kit(tmp_path)
    odb = odb_file(tmp_path)
    cmds = []
    base = pic2_runner(ev_over=dict(record_odb_sha256=SHA_ODB))

    def fake(cmd, **kw):
        if cmd[0] == "docker":
            cmds.append(cmd)
        return base(cmd, **kw)
    ok, why = DPF.run_pic2(dict(base_result(), odb_sha256=SHA_ODB), k, odb, "img", "docker", fake)
    assert ok, why
    c = cmds[0]
    assert "--memory=%dg" % DPF.DEF_MEM_GB in c and "--cpus=%d" % DPF.DEF_CPUS in c and DPF.DEF_MEM_GB == 40
    assert c[c.index("-u") + 1] == "%d:%d" % (os.getuid(), os.getgid())
    mounts = [c[i + 1] for i, x in enumerate(c) if x == "-v"]
    assert all(m.split(":")[0].startswith(str(k) + "/dpgflow.") for m in mounts), mounts          # the 1.6 GB DEF lands in the kit, not in $TMPDIR


def test_failing_evidence_this_run_wrote_is_deleted_at_the_path_the_judge_read(tmp_path, monkeypatch):
    k = planted_kit(tmp_path)
    mine = tmp_path / "elsewhere.json"
    monkeypatch.setenv("OT_PG_DIE_OBLIGATION", str(mine))
    ev = json.loads((DATA / "lepw_mus_base_pg_die_obligation.json").read_text())
    ev["record_odb_sha256"] = base_result()["odb_sha256"]
    ev.pop("schema")                                                                          # names this database, has no schema: the judge fails it

    def writer(res, kit, odb):
        mine.write_text(json.dumps(ev))
        return True, ""
    out = flow(tmp_path, k, writer=writer)
    assert out["verdict"] != PGC.PASS_DIE and not mine.exists() and any("deleted" in n for n in out["die_pg_flow"])
    assert not (k / PGC.OBLIGATION_NAME).exists()


@pytest.mark.parametrize("chunk", [1, 5, 13, 64, 1 << 20])
def test_the_real_writers_four_blank_indent_is_counted_and_continuation_lines_are_not(tmp_path, chunk):
    p = tmp_path / "ind.def"
    p.write_text(small_chunks_def().replace("\n- ", "\n    - ").replace("\n  + ", "\n      + "))
    assert [DPF._section_statements(p, s, chunk) for s in ("COMPONENTS", "SPECIALNETS", "NETS")] == [4, 2, 3]
    no_nl = tmp_path / "nonl.def"
    no_nl.write_text(small_chunks_def().rstrip("\n"))                                           # a file without a final newline
    assert DPF._section_statements(no_nl, "NETS", chunk) == 3


# ---- KIT_NOT_SELF_CONTAINED 12-22: the shipped file names no absolute path (kit_wave's SELFCONT check runs over every script a kit ships)
def test_the_shipped_die_plan_files_pass_kit_wave_selfcont(tmp_path):
    """the REAL SELFCONT_PY of kit_wave over a kit that holds the die_plan files signoff.py ships: it flagged `RT_CURRENT_DEFAULT = "/srv/.../rt/current"` of die_pg_flow.py
    (IMPOSSIBLE BIGDIR on the hub, MISSING anywhere else) and stopped every such kit; no SELFCONT row may name any of them"""
    import subprocess
    sys.path.insert(0, str(HERE.parent / "autopilot"))
    import kit_wave
    kit, work = tmp_path / "kit", tmp_path / "work"
    kit.mkdir(); work.mkdir()
    shipped = ("die_pg_flow.py", "pic2.py", "die_pg_stack14.py", "pg_connectivity.py", "merged_gds_drc.py", "signoff.py")
    for n in shipped:
        if (HERE / n).is_file():
            shutil.copy2(HERE / n, kit / n)
    assert (kit / "die_pg_flow.py").is_file()
    for mode in ("copy", "list"):
        out = subprocess.run([sys.executable, "-I", "-c", kit_wave.SELFCONT_PY, str(kit), str(work), mode], capture_output=True, text=True)
        rows = [ln for ln in out.stdout.splitlines() if ln.startswith("SELFCONT\t") and "die_pg_flow.py" in ln]
        assert rows == [], (mode, rows)
        assert re.search(r"SELFCONT_COUNT \d+ BAD 0", out.stdout) or "die_pg_flow" not in out.stdout, out.stdout[-400:]


def test_no_variable_searches_only_its_own_receipts_and_a_set_one_adds_the_rt_tree(tmp_path, monkeypatch):
    monkeypatch.delenv("OT_RT_CURRENT", raising=False)
    monkeypatch.setattr(DPF, "HERE", tmp_path / "flat")
    got = [str(p) for p in DPF.receipt_sources()]
    assert got[0] == str(tmp_path / "flat" / "supply_join") and not any("rt/current" in g or "/srv/" in g for g in got)
    monkeypatch.setenv("OT_RT_CURRENT", str(tmp_path / "rtdir"))
    assert str(tmp_path / "rtdir" / "tools" / "die_plan" / "supply_join") in [str(p) for p in DPF.receipt_sources()]
    monkeypatch.setenv("OT_RT_CURRENT", "  ")
    assert len(DPF.receipt_sources()) == 2                       # blank = unset
    monkeypatch.delenv("OT_RT_CURRENT")
    k = planted_kit(tmp_path)
    out = DPF.ensure_die_pg(base_result(), k, "x", "img", writer=lambda *a: 1 / 0)
    assert out["verdict"] == "FAIL" and "no supply-join receipt for ot_s81sl_capc5r (looked in" in out["die_pg_flow"][-1]       # fails by name, never silently


def test_signoff_hands_its_own_rt_tree_to_the_flow(tmp_path, monkeypatch):
    """signoff.py run from <rt>/<sha>/tools/die_plan exports that pinned sha dir as OT_RT_CURRENT for the flow (not the moving link); a kit copy has no rt tree: nothing is set and the flow fails by name"""
    import signoff as S
    sha = tmp_path / "rt" / "abc123"
    (sha / "tools" / "die_plan").mkdir(parents=True)
    os.symlink(sha, tmp_path / "rt" / "current")
    f = sha / "tools" / "die_plan" / "signoff.py"
    f.write_text("")
    assert S.rt_tree_of(f) == str(sha.resolve())
    assert S.rt_tree_of(tmp_path / "rt" / "current" / "tools" / "die_plan" / "signoff.py") == str(sha.resolve())     # through the link: still the sha dir
    kit_copy = tmp_path / "kit" / "signoff.py"
    kit_copy.parent.mkdir()
    kit_copy.write_text("")
    assert S.rt_tree_of(kit_copy) is None and S.rt_tree_of(HERE / "signoff.py") is None                              # kit copy, checkout
    monkeypatch.delenv("OT_RT_CURRENT", raising=False)
    with S.rt_tree_env(S.rt_tree_of(f)):
        assert os.environ["OT_RT_CURRENT"] == str(sha.resolve())
        seen = [str(p) for p in DPF.receipt_sources()]
    assert "OT_RT_CURRENT" not in os.environ and str(sha.resolve() / "tools" / "die_plan" / "supply_join") in seen
    monkeypatch.setenv("OT_RT_CURRENT", "/caller/rt")                                                                # the caller's value wins and stays
    with S.rt_tree_env(S.rt_tree_of(f)):
        assert os.environ["OT_RT_CURRENT"] == "/caller/rt"
    assert os.environ["OT_RT_CURRENT"] == "/caller/rt"
    monkeypatch.delenv("OT_RT_CURRENT")
    with S.rt_tree_env(S.rt_tree_of(kit_copy)):                                                                      # kit copy: nothing set, the flow names what is missing
        assert "OT_RT_CURRENT" not in os.environ
        k = planted_kit(tmp_path)
        monkeypatch.setattr(DPF, "HERE", tmp_path / "flat")
        out = DPF.ensure_die_pg(base_result(), k, "x", "img", writer=lambda *a: 1 / 0)
    assert out["verdict"] == "FAIL" and "no supply-join receipt for ot_s81sl_capc5r" in out["die_pg_flow"][-1] and "does not run from an rt tree" in out["die_pg_flow"][-1]


def test_a_kit_copy_carries_its_receipts_and_needs_no_rt_tree(tmp_path, monkeypatch):
    """copy_signoff_bundle ships supply_join/ with the kit: the kit's copy of the flow finds the receipt with no rt tree and no OT_RT_CURRENT; a kit copied before that fails by name with the refresh hint"""
    import signoff as S
    monkeypatch.delenv("OT_RT_CURRENT", raising=False)
    kit = tmp_path / "kit"
    S.copy_signoff_bundle(kit, HERE)
    assert (kit / "supply_join" / "ot_s81sl_capc5r.json").read_bytes() == (HERE / "supply_join" / "ot_s81sl_capc5r.json").read_bytes()
    (kit / "supply_join" / "kit_own.json").write_text("{}")
    monkeypatch.setattr(DPF, "HERE", kit)                                    # the flow as the kit runs it: its own dir, no rt tree above it
    assert DPF.masters_without_receipt(base_result(), kit) == []
    copied, kept = DPF.stage_receipts(kit)                                    # source dir == kit dir: nothing to copy, nothing differs
    assert not copied and not kept
    # a receipt the kit holds with other bytes survives a bundle refresh
    (kit / "supply_join" / "ot_s81sl_capc5r.json").write_text('{"own": 1}')
    S.copy_signoff_bundle(kit, HERE)
    assert json.loads((kit / "supply_join" / "ot_s81sl_capc5r.json").read_text()) == {"own": 1}
    # an old kit (copied before): no receipts -> fails by name, with the hint
    old = tmp_path / "oldkit"
    S.copy_signoff_bundle(old, HERE)
    shutil.rmtree(old / "supply_join")
    monkeypatch.setattr(DPF, "HERE", old)
    k = planted_kit(tmp_path)
    out = DPF.ensure_die_pg(base_result(), k, "x", "img", writer=lambda *a: 1 / 0)
    assert out["verdict"] == "FAIL" and "no supply-join receipt for ot_s81sl_capc5r" in out["die_pg_flow"][-1] and "refresh its tool bundle" in out["die_pg_flow"][-1]
