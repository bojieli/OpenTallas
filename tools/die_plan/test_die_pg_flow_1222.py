"""DIE-PG-FLOW 12-22: a planted kit with the capc5r islands (the real lepw_mus_base PG result: 62 die obligations, 8 of them untied) ends ROUTED (PASS-WITH-DIE-OBLIGATION) with no hand
step; dropping the receipt, the evidence or the binding files keeps it NOT-ROUTED.  The DEF + pic2.py step is replaced by a writer that installs the real file-derived evidence."""
import copy
import hashlib
import json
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
    assert (k / "supply_join" / "ot_s81sl_capc5r.json").read_bytes() == before and any("differ from the repo's" in n for n in out["die_pg_flow"])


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


def test_the_real_receipt_in_the_repo_is_what_gets_staged(tmp_path):
    k = tmp_path / "kit"
    k.mkdir()
    copied, kept = DPF.stage_receipts(k)
    assert "ot_s81sl_capc5r.json" in copied and not kept
    assert (k / "supply_join" / "ot_s81sl_capc5r.json").read_bytes() == REAL_RECEIPT.read_bytes()
    assert DPF.stage_receipts(k) == ([], [])                                                         # idempotent


def test_write_def_runs_docker_read_only_on_the_database(tmp_path):
    odb = tmp_path / "6_final.odb"
    odb.write_bytes(b"odb")
    calls = []

    def fake(cmd, **kw):
        calls.append(cmd)
        (tmp_path / "w" / "base.def").write_text("DEF")
        return type("R", (), dict(returncode=0, stdout="", stderr=""))()
    (tmp_path / "w").mkdir()
    assert DPF.write_def(odb, tmp_path / "w", "img", "docker", fake) == (True, "")
    cmd = calls[0]
    assert cmd[:3] == ["docker", "run", "--rm"] and "%s:/in:ro" % (tmp_path / "w" / "in") in cmd and "%s:/pg" % (tmp_path / "w") in cmd and "img" in cmd
    assert (tmp_path / "w" / "in" / "base.odb").read_bytes() == b"odb" and "write_def /pg/base.def" in (tmp_path / "w" / "wdef.tcl").read_text()
    assert DPF.write_def(odb, tmp_path / "w2", "img", "docker", lambda c, **k: type("R", (), dict(returncode=1, stdout="", stderr=""))()) == (False, "write_def failed (rc 1)")


def test_run_pic2_builds_the_recipe_command_and_installs_the_output(tmp_path, monkeypatch):
    k = planted_kit(tmp_path)
    (k / "stack13.lef").write_text("")
    (k / "freeze.json").write_text(json.dumps(dict(type="dsdv_slice_x")))
    odb = tmp_path / "6_final.odb"
    odb.write_bytes(b"odb")
    seen = []

    def fake(cmd, **kw):
        seen.append(cmd)
        if cmd[0] == "docker":
            Path(cmd[cmd.index("-v") + 3].split(":")[0], "base.def").write_text("DEF")
        else:
            Path(cmd[-1]).write_text((DATA / "lepw_mus_base_pg_die_obligation.json").read_text())
        return type("R", (), dict(returncode=0, stdout="", stderr=""))()
    ok, why = DPF.run_pic2(base_result(), k, odb, "img", "docker", fake)
    assert ok, why
    py = [c for c in seen if c[0] != "docker"][0]
    assert py[1:3] == ["-I", str(DPF.PIC2)] and py[4] == str(k / "stack13.lef") and py[5] == str(k / "macros") and py[7] == str(k / "kit_plan.json") and py[8] == "dsdv_slice_x" and py[9] == str(DPF.HERE)
    assert (k / PGC.OBLIGATION_NAME).is_file() and not list(k.glob("dpgflow.*"))                     # the work dir is gone


def test_pic2_is_the_reviewed_file():
    assert hashlib.sha256(DPF.PIC2.read_bytes()).hexdigest().startswith("fcebb1304a40")


def test_signoff_runs_the_flow_after_the_pg_check_and_ships_the_modules():
    import signoff as S
    src = (HERE / "signoff.py").read_text()
    assert "result = DPF.ensure_die_pg(result, disc.get(\"kit\"), disc.get(\"odb\"), image, docker)" in src
    assert "die_pg_flow.py" in S.OPTIONAL_SIGNOFF_BUNDLE and "pic2.py" in S.OPTIONAL_SIGNOFF_BUNDLE


def test_obligations_that_name_no_macro_are_not_treated_as_covered(tmp_path):
    k = planted_kit(tmp_path)
    res = base_result()
    for o in res["die_obligations"]:
        o["macro_instances"] = []
    out = flow(tmp_path, k, res=res, writer=lambda *a: 1 / 0)
    assert "no macro instance named" in out["die_pg_flow"][-1] and not (k / PGC.OBLIGATION_NAME).exists()
