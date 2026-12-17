"""pcclk_record: every refusal (bad verdict, bad sha, record mismatch, log mismatch, duplicate in file / manifest, tab), and the
accepted path (one append, .bak, commit called, diff and sha printed) -- on a temp COORD_DIR with a fake coord-commit.sh."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import pcclk_record as P

A = "4c310d109d12410fd6d695c8d4d212721f7da54f06f836117da9fe62456af618"
B = "80948f3e59bd71dc7a8b07e2cc92b3e3c66b21af7b04077e895f07e695586280"
OLD = "0bc45d3340940c5148a67725a5b7da8861d4ad789029e07f1f5819c3566b0a15"
LOG = (f"rt x pc_clk_check y\n== u gen record odb {A[:16]} copy OK\n"
       'PCCLK {"instances": 3, "open": 0, "verdict": "PASS"} [{"inst": "a"}]\n'
       f"== u2 record odb {B[:16]} db {B[:16]} MATCH\n"
       'PCCLK {"instances": 3, "open": 1, "verdict": "OPEN"} []\n')
RECORDS = {("h1", "/r/a.json"): [A], ("h2", "/r/b.json"): [B]}


def _setup(tmp_path, monkeypatch, rows, log=LOG):
    c = tmp_path / "coord"
    (c / "lanes").mkdir(parents=True)
    (c / "bin").mkdir()
    (c / "lanes" / "PCCLK-CHECK.tsv").write_text(f"# db_sha256 PASS|OPEN|NOT-RUN note\n{OLD}\tPASS\tkv3_pc_v3\n")
    cc = c / "bin" / "coord-commit.sh"
    cc.write_text(f"#!/bin/bash\necho \"$@\" >> {c}/commits.log\necho PUSHED fake\n")
    cc.chmod(0o755)
    (tmp_path / "run.log").write_text(log)
    m = tmp_path / "m.json"
    m.write_text(json.dumps({"log": str(tmp_path / "run.log"), "rows": rows}))
    monkeypatch.setenv("COORD_DIR", str(c))
    return c, m


def _row(db=A, v="PASS", host="h1", path="/r/a.json", note="n"):
    return dict(db_sha256=db, verdict=v, note=note, record_host=host, record_signoff=path)


def _run(m, capsys):
    rc = P.main([str(m)], record_sha_fn=lambda h, p: RECORDS.get((h, p), []))
    return rc, capsys.readouterr().out


def test_accepts_verified_rows_appends_once_and_commits(tmp_path, monkeypatch, capsys):
    c, m = _setup(tmp_path, monkeypatch, [_row(), _row(B, "OPEN", "h2", "/r/b.json")])
    before = (c / "lanes" / "PCCLK-CHECK.tsv").read_text()
    rc, out = _run(m, capsys)
    after = (c / "lanes" / "PCCLK-CHECK.tsv").read_text()
    assert rc == 0 and after == before + f"{A}\tPASS\tn\n{B}\tOPEN\tn\n"
    assert "PUSHED fake" in out and "appended 2 row(s)" in out and f"+{A}\tPASS" in out
    assert list((c / "lanes").glob("PCCLK-CHECK.tsv.bak-pcclk-*"))
    assert "lanes/PCCLK-CHECK.tsv" in (c / "commits.log").read_text()


def _refused(tmp_path, monkeypatch, capsys, rows, needle, log=LOG):
    c, m = _setup(tmp_path, monkeypatch, rows, log)
    before = (c / "lanes" / "PCCLK-CHECK.tsv").read_text()
    rc, out = _run(m, capsys)
    assert rc == 2 and "REFUSED" in out and needle in out, out
    assert (c / "lanes" / "PCCLK-CHECK.tsv").read_text() == before
    assert not (c / "commits.log").exists()


def test_refuses_bad_verdict(tmp_path, monkeypatch, capsys):
    _refused(tmp_path, monkeypatch, capsys, [_row(v="MAYBE")], "not in")


def test_refuses_record_sha_mismatch(tmp_path, monkeypatch, capsys):
    _refused(tmp_path, monkeypatch, capsys, [_row(path="/r/b.json")], "!= db")


def test_refuses_log_verdict_mismatch(tmp_path, monkeypatch, capsys):
    _refused(tmp_path, monkeypatch, capsys, [_row(B, "PASS", "h2", "/r/b.json")], "run log verdict 'OPEN' != 'PASS'")


def test_refuses_db_without_a_log_line(tmp_path, monkeypatch, capsys):
    _refused(tmp_path, monkeypatch, capsys, [_row()], "run log verdict None", log="nothing here\n")


def test_refuses_duplicate_already_in_file(tmp_path, monkeypatch, capsys):
    global RECORDS
    RECORDS[("h3", "/r/old.json")] = [OLD]
    log = LOG + f"== old record odb {OLD[:16]}\n" + 'PCCLK {"verdict": "PASS"}\n'
    _refused(tmp_path, monkeypatch, capsys, [_row(OLD, host="h3", path="/r/old.json")], "already in", log=log)


def test_refuses_duplicate_within_manifest(tmp_path, monkeypatch, capsys):
    _refused(tmp_path, monkeypatch, capsys, [_row(), _row()], "within the manifest")


def test_refuses_tab_in_note_and_bad_sha(tmp_path, monkeypatch, capsys):
    _refused(tmp_path, monkeypatch, capsys, [_row(note="a\tb")], "tab or newline")
    _refused(tmp_path / "x", monkeypatch, capsys, [_row(db="abc")], "not a 64-hex")


def test_dry_run_writes_nothing(tmp_path, monkeypatch, capsys):
    c, m = _setup(tmp_path, monkeypatch, [_row()])
    before = (c / "lanes" / "PCCLK-CHECK.tsv").read_text()
    rc = P.main([str(m), "--dry-run"], record_sha_fn=lambda h, p: RECORDS.get((h, p), []))
    assert rc == 0 and (c / "lanes" / "PCCLK-CHECK.tsv").read_text() == before


def test_log_verdicts_pairs_header_with_its_line():
    assert P.log_verdicts(LOG) == {A[:16]: "PASS", B[:16]: "OPEN"}
