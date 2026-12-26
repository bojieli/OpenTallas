"""LINT-FULL 12-25 (COUNT: 31 of 32 signed records with lint FAIL held only 40 of their errors): the record keeps every lint error; a very long list goes to a side file
named with sha256 and n_errors, and a reader of `errors` alone never takes the shortened list for the whole one."""
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent / "fleet")]
import count_signoff  # noqa: E402
import sdc_lint  # noqa: E402
import signoff  # noqa: E402
from test_signoff_rebind_1223 import w  # noqa: E402,F401  (fixture)

NOISE = "parse (fail-closed): line %d"           # excused by count_signoff.timing_masked while the unconstrained check passed
REAL = "clock period 900 ps removes the check"


def block(tmp_path, monkeypatch, errors):
    monkeypatch.setattr(sdc_lint, "lint", lambda text, **k: list(errors))
    sdc = tmp_path / "constraint.sdc"
    sdc.write_text("create_clock -name clk -period 833\n")
    ports = dict(clock_ports=["clk"], inputs=[], outputs=[])
    return signoff.store_lint_errors(signoff.run_sdc_lint(dict(sdc=str(sdc), sdc_source="kit"), ports), tmp_path)


def masked(blk):
    return count_signoff.timing_masked(dict(checks=dict(unconstrained=dict(verdict="PASS"), sdc_lint=blk)))


def test_every_error_is_in_the_record(tmp_path, monkeypatch):
    errs = [NOISE % i for i in range(60)] + [REAL]
    b = block(tmp_path, monkeypatch, errs)
    assert b["verdict"] == "FAIL" and b["errors"] == errs and b["n_errors"] == 61 and "errors_file" not in b
    assert not (tmp_path / signoff.LINT_ERRORS_FILE).exists()
    assert REAL in masked(b)                                   # entry 61: with a list cut at 40 the count reader excused this record
    assert masked(dict(b, errors=errs[:40])) == ""


def test_a_very_long_list_goes_to_a_side_file(tmp_path, monkeypatch):
    monkeypatch.setattr(signoff, "LINT_INLINE_BYTES", 2000)
    errs = [NOISE % i for i in range(200)] + [REAL]
    b = block(tmp_path, monkeypatch, errs)
    f = tmp_path / b["errors_file"]
    assert f.suffix == ".json" and json.loads(f.read_text()) == errs and b["n_errors"] == 201
    assert b["errors_sha256"] == hashlib.sha256(f.read_bytes()).hexdigest()
    assert b["errors"][0] == errs[0] and b["errors"][:-1] == errs[:signoff.LINT_INLINE_KEPT]
    assert "TRUNCATED" in masked(b)                             # fails closed for a reader that never opens the side file
    assert "201 errors (first: " + errs[0] in signoff._detail("sdc_lint", b)
    rec = dict(sdc_lint=b)
    assert signoff.lint_errors_side_file(rec, tmp_path) == (f, None)
    f.write_text("[]")
    assert "another sha256" in signoff.lint_errors_side_file(rec, tmp_path)[1]
    f.unlink()
    assert "missing" in signoff.lint_errors_side_file(rec, tmp_path)[1]


def test_cmd_run_stores_the_list_beside_the_record():
    src = (HERE / "signoff.py").read_text()
    assert 'rec["sdc_lint"] = store_lint_errors(run_sdc_lint(disc, ports, mpol), out)' in src


def test_rebind_takes_the_side_file_along_or_refuses(w):  # noqa: F811
    data = json.dumps([REAL]).encode()
    w.rec["sdc_lint"] = dict(verdict="FAIL", errors=[REAL], n_errors=1, errors_file=signoff.LINT_ERRORS_FILE, errors_sha256=hashlib.sha256(data).hexdigest())
    assert w.run("a") == 4 and not (w.tmp / "a").exists()       # the side file is missing
    (w.tmp / "old" / signoff.LINT_ERRORS_FILE).write_bytes(data)
    assert w.run("b") == 0
    assert (w.tmp / "b" / signoff.LINT_ERRORS_FILE).read_bytes() == data
