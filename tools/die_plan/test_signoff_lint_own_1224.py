"""LINT-OWN 12-24 (COORD / COUNT-AUDIT, HEAD dchn): the lint block carries sdc_sha256 / ports_sha256 / lint_ports_sha256; a context that names ports the database
does not have is FAIL (the one place the word 'donor' is used); verify_lint_block and `relint` check a record / re-lint one unit without STA."""
import hashlib
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sdc_lint  # noqa: E402
import signoff  # noqa: E402

DB = dict(clock_ports=["ck"], inputs=["a", "b"], outputs=["q"])
CTX = dict(period_ps=833.0, insertion_ps=250.0, insertion_tol_ps=40.0, clock_ports=["ck"], inputs=["a", "b"], outputs=["q"])
SDC = "create_clock -name clk -period 833\n"


@pytest.fixture
def calls(monkeypatch):
    seen = []
    monkeypatch.setattr(sdc_lint, "lint", lambda text, **k: seen.append(1) or [])
    return seen


def run(tmp_path, ports=DB, sdc=SDC, **extra):
    s = tmp_path / "constraint.sdc"
    s.write_text(sdc)
    c = tmp_path / "sdc_lint.json"
    c.write_text(json.dumps(dict(CTX, **extra)))
    return signoff.run_sdc_lint(dict(sdc=str(s), sdc_lint_ctx=str(c), sdc_source="kit"), ports)


def test_the_block_carries_the_sdc_and_both_port_shas(tmp_path, calls):
    r = run(tmp_path)
    assert r["verdict"] == "PASS"
    assert r["sdc_sha256"] == hashlib.sha256(SDC.encode()).hexdigest()
    assert r["ports_sha256"] == signoff.ports_digest(DB) == r["lint_ports_sha256"]
    assert r["lint_context"].endswith("sdc_lint.json")


def test_another_sdc_or_other_ports_change_the_shas(tmp_path, calls):
    a = run(tmp_path)
    b = run(tmp_path, sdc=SDC + "# x\n")
    c = run(tmp_path, ports=dict(DB, outputs=["q", "r"]), outputs=["q", "r"])
    assert a["sdc_sha256"] != b["sdc_sha256"] and a["ports_sha256"] != c["ports_sha256"]


def test_a_context_copied_from_another_unit_is_refused_and_not_linted(tmp_path, calls):
    r = run(tmp_path, clock_ports=["k_L"], inputs=["k_any", "k_lo"], outputs=["cw_q"])
    assert r["verdict"] == "FAIL" and "donor sdc_lint.json" in r["errors"][0] and "cw_q" in r["errors"][0]
    assert r["insertion_ps_source"] == "donor sdc_lint.json" and "cw_q" in r["foreign_ports"]
    assert calls == [], "a foreign context must not be evaluated"
    assert r["lint_ports_sha256"] != r["ports_sha256"]


def test_a_donor_insertion_source_in_the_context_is_refused(tmp_path, calls):
    r = run(tmp_path, insertion_ps_source="donor sdc_lint.json (old build)")
    assert r["verdict"] == "FAIL" and "donor" in r["errors"][0] and calls == []


def test_an_own_context_is_never_labelled_with_the_foreign_word(tmp_path, calls):
    r = run(tmp_path)
    assert "donor" not in json.dumps(r)


def test_a_subset_of_the_database_ports_is_own(tmp_path, calls):
    assert run(tmp_path, ports=dict(DB, inputs=["a", "b", "c"]))["verdict"] == "PASS"


def test_empty_database_ports_cannot_be_compared(tmp_path, calls):
    r = run(tmp_path, ports={})
    assert r["verdict"] == "NOT RUN" and r["tool_error"] and calls == []


def good_block(tmp_path):
    return dict(checks=dict(sdc_lint=dict(run(tmp_path), sdc=str(tmp_path / "constraint.sdc"))))


def test_verify_accepts_a_good_block_and_names_each_defect(tmp_path, calls):
    rec = good_block(tmp_path)
    assert signoff.verify_lint_block(rec) == []
    for key, text in (("sdc_sha256", "no sdc_sha256"), ("ports_sha256", "no ports_sha256")):
        bad = json.loads(json.dumps(rec))
        del bad["checks"]["sdc_lint"][key]
        assert any(text in w for w in signoff.verify_lint_block(bad))
    bad = json.loads(json.dumps(rec))
    bad["checks"]["sdc_lint"]["sdc_sha256"] = "0" * 64
    assert any("differs" in w for w in signoff.verify_lint_block(bad))
    bad = json.loads(json.dumps(rec))
    bad["checks"]["sdc_lint"]["lint_ports_sha256"] = "1" * 64
    assert any("lint_ports_sha256" in w for w in signoff.verify_lint_block(bad))
    bad = json.loads(json.dumps(rec))
    bad["checks"]["sdc_lint"]["insertion_ps_source"] = "donor sdc_lint.json (no insertion_ps_source field)"
    assert any("donor" in w for w in signoff.verify_lint_block(bad))
    assert signoff.verify_lint_block({}) == ["no sdc_lint block"]


def test_relint_writes_the_block_and_the_exit_code_follows_the_verdict(tmp_path, calls, capsys):
    (tmp_path / "constraint.sdc").write_text(SDC)
    (tmp_path / "sdc_lint.json").write_text(json.dumps(CTX))
    (tmp_path / "ports.json").write_text(json.dumps(DB))
    out = tmp_path / "out.json"
    args = ["relint", "--sdc", str(tmp_path / "constraint.sdc"), "--ctx", str(tmp_path / "sdc_lint.json"), "--ports", str(tmp_path / "ports.json"), "--out", str(out)]
    assert signoff.main(args) == 0
    assert json.loads(out.read_text())["sdc_sha256"] == hashlib.sha256(SDC.encode()).hexdigest()
    (tmp_path / "ports.json").write_text(json.dumps(dict(DB, outputs=["zz"])))
    assert signoff.main(args) == 1 and json.loads(out.read_text())["verdict"] == "FAIL"
    rec = tmp_path / "rec.json"                                                       # --ports may be a sign-off record
    rec.write_text(json.dumps(dict(corners=dict(tt=dict(done=True, **DB)))))
    assert signoff.main(args[:-4] + ["--ports", str(rec), "--out", str(out)]) == 0


def test_a_bus_named_by_its_base_in_the_context_is_the_buses_bits_in_the_database(tmp_path, calls):
    """real record (SIGN-QC-SLE cl9_so_i2): context clock port fclk_in_cmd_ei, database ports fclk_in_cmd_ei[0]"""
    r = run(tmp_path, ports=dict(clock_ports=["ck", "fclk_in_cmd_ei[0]"], inputs=["a", "b"], outputs=["q"]), clock_ports=["ck", "fclk_in_cmd_ei"])
    assert r["verdict"] == "PASS"
    r = run(tmp_path, ports=dict(clock_ports=["ck", "fclk_in_cmd_ei[0]"], inputs=["a", "b"], outputs=["q"]), clock_ports=["ck", "fclk_in_other"])
    assert r["verdict"] == "FAIL" and "fclk_in_other" in r["errors"][0]


@pytest.mark.parametrize("ports, ctx", [
    (dict(clock_ports=["ck", "f[0]"], inputs=["a", "b[0]", "b[1]"], outputs=["q"]), dict(clock_ports=["ck", "f"], inputs=["a", "b"])),     # buses by their base
    (dict(DB, inputs=["a", "b", "c"]), {})])                                                                                         # part of the ports
def test_verify_accepts_every_context_the_lint_accepts(tmp_path, calls, ports, ctx):
    r = run(tmp_path, ports=ports, **ctx)
    assert r["verdict"] == "PASS" and r["lint_ports_sha256"] != r["ports_sha256"] and r["n_foreign_ports"] == 0
    assert signoff.verify_lint_block(dict(checks=dict(sdc_lint=r))) == []
    for bad in (dict(r, n_foreign_ports=2), {k: v for k, v in r.items() if k != "n_foreign_ports"}):
        assert any("n_foreign_ports" in w for w in signoff.verify_lint_block(dict(checks=dict(sdc_lint=bad))))


def test_verify_sees_a_context_file_changed_after_the_lint(tmp_path, calls):
    rec = good_block(tmp_path)
    ctx = tmp_path / "sdc_lint.json"
    ctx.write_text(json.dumps(dict(CTX, outputs=["z"])))
    assert any("lint context now at" in w for w in signoff.verify_lint_block(rec))
    ctx.write_text("[1]")
    assert any("unreadable" in w for w in signoff.verify_lint_block(rec))
    ctx.unlink()
    assert signoff.verify_lint_block(rec) == []


def test_ports_digest_ignores_order_and_repeats():
    assert signoff.ports_digest(dict(DB, inputs=["b", "a", "b"])) == signoff.ports_digest(DB)


@pytest.mark.parametrize("ctx, db, foreign", [
    (["d[3]", "d[0]"], ["d"], []),                    # bits in the context, the bus name in the database
    (["d"], ["d[3]", "d[0]"], []),                    # the other way round
    (["m[1][2]"], ["m"], []),                         # two indices
    (["d[3]", "e[3]"], ["d"], ["e[3]"]),              # named as the context writes it
    (["d_x[3]"], ["d"], ["d_x[3]"])])
def test_foreign_ports_compares_bus_names_on_both_sides(tmp_path, calls, ctx, db, foreign):
    ports = dict(DB, inputs=db)
    assert signoff.foreign_ports(dict(CTX, inputs=ctx), ports) == foreign
    r = run(tmp_path, ports=ports, inputs=ctx)
    assert (r["verdict"], r["n_foreign_ports"]) == ("FAIL" if foreign else "PASS", len(foreign))
