"""pcclk_record: binding of a verdict to the db the tool judged, every refusal (and that a refusal writes nothing, not even a .bak),
the later-non-PASS rule, the lock, newline repair, commit failure / commit retry -- on a temp COORD_DIR with a fake coord-commit."""
import fcntl
import json
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import pcclk_record as P

A = "4c310d109d12410fd6d695c8d4d212721f7da54f06f836117da9fe62456af618"
B = "80948f3e59bd71dc7a8b07e2cc92b3e3c66b21af7b04077e895f07e695586280"
C = "b780680cc9506653f0fda36a6d11d37fcafcbd8bf600115c4b76fb854432a8a5"
OLD = "0bc45d3340940c5148a67725a5b7da8861d4ad789029e07f1f5819c3566b0a15"


def line(db, v):
    """a PCCLK line of the identity-printing pc_clk_check"""
    return f'PCCLK {{"instances": 3, "open": 0, "verdict": "{v}", "db_sha256": "{db}"}} [{{"inst": "x"}}]\n'


LOG = "rt x\n== wrapper header (not trusted for identity)\n" + line(A, "PASS") + line(B, "OPEN")
RECORDS = {("h1", "/r/a.json"): [A], ("h2", "/r/b.json"): [B], ("h3", "/r/old.json"): [OLD], ("h4", "/r/two.json"): [A, C]}


def _setup(tmp_path, monkeypatch, rows, log=LOG, commit_rc=0, body=None):
    c = tmp_path / "coord"
    (c / "lanes").mkdir(parents=True)
    (c / "bin").mkdir()
    (c / "lanes" / "PCCLK-CHECK.tsv").write_text(body if body is not None else
                                                 f"# db_sha256 PASS|OPEN|NOT-RUN note\n{OLD}\tPASS\tkv3_pc_v3\n")
    cc = c / "bin" / "coord-commit.sh"
    cc.write_text(f"#!/bin/bash\necho \"$@\" >> {c}/commits.log\necho PUSHED fake\nexit {commit_rc}\n")
    cc.chmod(0o755)
    (tmp_path / "run.log").write_text(log)
    m = tmp_path / "m.json"
    m.write_text(json.dumps({"log": str(tmp_path / "run.log"), "rows": rows}))
    monkeypatch.setenv("COORD_DIR", str(c))
    monkeypatch.setattr(P, "uncommitted", lambda coord: (c / "dirty").exists())
    return c, m


def _row(db=A, v="PASS", host="h1", path="/r/a.json", note="n"):
    return dict(db_sha256=db, verdict=v, note=note, record_host=host, record_signoff=path)


def _run(m, capsys, *extra):
    rc = P.main([str(m), *extra], record_sha_fn=lambda h, p: RECORDS.get((h, p), []))
    return rc, capsys.readouterr().out


def _tsv(c):
    return (c / "lanes" / "PCCLK-CHECK.tsv").read_text()


def test_accepts_verified_rows_appends_once_and_commits(tmp_path, monkeypatch, capsys):
    c, m = _setup(tmp_path, monkeypatch, [_row(), _row(B, "OPEN", "h2", "/r/b.json")])
    before = _tsv(c)
    rc, out = _run(m, capsys)
    assert rc == 0 and _tsv(c) == before + f"{A}\tPASS\tn\n{B}\tOPEN\tn\n"
    assert "PUSHED fake" in out and "appended 2 row(s)" in out and f"+{A}\tPASS" in out
    assert len(list((c / "lanes").glob("PCCLK-CHECK.tsv.bak-pcclk-*"))) == 1
    assert "lanes/PCCLK-CHECK.tsv" in (c / "commits.log").read_text()


def _refused(tmp_path, monkeypatch, capsys, rows, needle, log=LOG, body=None):
    c, m = _setup(tmp_path, monkeypatch, rows, log, body=body)
    before = _tsv(c)
    rc, out = _run(m, capsys)
    assert rc == 2 and "REFUSED" in out and needle in out, out
    assert _tsv(c) == before
    assert not (c / "commits.log").exists()
    assert not list((c / "lanes").glob("PCCLK-CHECK.tsv.bak-pcclk-*")), "a refusal must not leave a .bak"


def test_refuses_bad_verdict(tmp_path, monkeypatch, capsys):
    _refused(tmp_path, monkeypatch, capsys, [_row(v="MAYBE")], "not in")


def test_refuses_record_sha_mismatch(tmp_path, monkeypatch, capsys):
    _refused(tmp_path, monkeypatch, capsys, [_row(path="/r/b.json")], "is not exactly this db")


def test_refuses_record_with_two_odb_shas(tmp_path, monkeypatch, capsys):
    _refused(tmp_path, monkeypatch, capsys, [_row(host="h4", path="/r/two.json")], "is not exactly this db")


def test_refuses_log_verdict_mismatch(tmp_path, monkeypatch, capsys):
    _refused(tmp_path, monkeypatch, capsys, [_row(B, "PASS", "h2", "/r/b.json")], "run log verdict ['OPEN'] != 'PASS'")


def test_refuses_conflicting_verdicts_in_the_log(tmp_path, monkeypatch, capsys):
    _refused(tmp_path, monkeypatch, capsys, [_row()], "conflicting verdicts", log=LOG + line(A, "OPEN"))


def test_identity_comes_from_the_tool_line_not_the_header(tmp_path, monkeypatch, capsys):
    # a header naming A followed by a line whose tool-computed sha is C: the verdict belongs to C, so A has none
    log = f"== x record odb {A[:16]} copy OK\n" + line(C, "PASS")
    _refused(tmp_path, monkeypatch, capsys, [_row()], "run log verdict None", log=log)


def test_old_tool_log_needs_a_matching_header(tmp_path, monkeypatch, capsys):
    old_line = 'PCCLK {"instances": 3, "open": 0, "verdict": "PASS"} []\n'
    for hdr in (f"== r record odb {A[:16]} db {C[:16]} MISMATCH\n", f"== r record odb {A[:16]} copy FAILED\n"):
        _refused(tmp_path / hdr[-8:-1], monkeypatch, capsys, [_row()], "run log verdict None", log=hdr + old_line)
    # a stale header: a crash, then a non-matching '==' line, then a PASS -> not attributed to A
    stale = f"== r record odb {A[:16]} copy OK\nTraceback ...\n== something else\n" + old_line
    _refused(tmp_path / "stale", monkeypatch, capsys, [_row()], "run log verdict None", log=stale)


def test_old_tool_log_with_copy_ok_header_is_accepted(tmp_path, monkeypatch, capsys):
    log = f"== r record odb {A[:16]} copy OK\n" + 'PCCLK {"instances": 3, "open": 0, "verdict": "PASS"} []\n'
    c, m = _setup(tmp_path, monkeypatch, [_row()], log)
    rc, _ = _run(m, capsys)
    assert rc == 0 and _tsv(c).endswith(f"{A}\tPASS\tn\n")


def test_refuses_pass_for_a_db_already_present_but_allows_a_later_open(tmp_path, monkeypatch, capsys):
    log = LOG + line(OLD, "PASS")
    _refused(tmp_path, monkeypatch, capsys, [_row(OLD, "PASS", "h3", "/r/old.json")], "already in the file", log=log)
    c, m = _setup(tmp_path / "o", monkeypatch, [_row(OLD, "OPEN", "h3", "/r/old.json")], LOG + line(OLD, "OPEN"))
    rc, _ = _run(m, capsys)
    assert rc == 0 and _tsv(c).endswith(f"{OLD}\tOPEN\tn\n")


def test_refuses_duplicate_within_manifest_and_empty(tmp_path, monkeypatch, capsys):
    _refused(tmp_path, monkeypatch, capsys, [_row(), _row()], "within the manifest")
    _refused(tmp_path / "e", monkeypatch, capsys, [], "empty manifest")


def test_refuses_tab_control_and_line_break_characters(tmp_path, monkeypatch, capsys):
    for i, bad in enumerate(("a\tb", "a\x00b", "a b", "a\x0bb", "a\x0cb", "a\x1eb", "a\x85b")):
        _refused(tmp_path / f"c{i}", monkeypatch, capsys, [_row(note=bad)], "control / line-break")
    _refused(tmp_path / "s", monkeypatch, capsys, [_row(db="abc")], "not a 64-hex")


def test_lock_held_elsewhere_blocks_the_write(tmp_path, monkeypatch, capsys):
    c, m = _setup(tmp_path, monkeypatch, [_row()])
    before = _tsv(c)
    fd = os.open(c / ".coord.lock", os.O_RDWR | os.O_CREAT)
    fcntl.flock(fd, fcntl.LOCK_EX)
    try:
        rc, out = _run(m, capsys, "--lock-timeout", "1")
    finally:
        fcntl.flock(fd, fcntl.LOCK_UN)
        os.close(fd)
    assert rc == 2 and "lock busy" in out and _tsv(c) == before


def test_repairs_a_missing_trailing_newline(tmp_path, monkeypatch, capsys):
    c, m = _setup(tmp_path, monkeypatch, [_row()], body=f"{OLD}\tPASS\tno newline at end")
    rc, _ = _run(m, capsys)
    assert rc == 0 and _tsv(c) == f"{OLD}\tPASS\tno newline at end\n{A}\tPASS\tn\n"


def test_commit_failure_exits_1_and_a_rerun_retries_the_commit(tmp_path, monkeypatch, capsys):
    c, m = _setup(tmp_path, monkeypatch, [_row()], commit_rc=1)
    rc, out = _run(m, capsys)
    assert rc == 1 and "COMMIT FAILED" in out and "Re-run the same manifest" in out
    body = _tsv(c)
    (c / "dirty").write_text("")                         # git would now report the file modified
    (c / "bin" / "coord-commit.sh").write_text(f"#!/bin/bash\necho \"$@\" >> {c}/commits.log\necho PUSHED fake\n")
    rc, out = _run(m, capsys)
    assert rc == 0 and "COMMIT RETRY" in out and _tsv(c) == body          # committed, not appended twice
    assert (c / "commits.log").read_text().count("lanes/PCCLK-CHECK.tsv") == 2
    # once committed (clean), the same manifest is a duplicate again
    (c / "dirty").unlink()
    rc, out = _run(m, capsys)
    assert rc == 2 and "already in the file" in out


def test_dry_run_writes_nothing(tmp_path, monkeypatch, capsys):
    c, m = _setup(tmp_path, monkeypatch, [_row()])
    before = _tsv(c)
    rc, _ = _run(m, capsys, "--dry-run")
    assert rc == 0 and _tsv(c) == before and not list((c / "lanes").glob("*.bak-pcclk-*"))


def test_log_verdicts_binds_to_the_tools_db_sha():
    assert P.log_verdicts(LOG) == {A: {"PASS"}, B: {"OPEN"}}
