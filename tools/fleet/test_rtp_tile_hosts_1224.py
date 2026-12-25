"""COUNT-AUDIT 12-24 on #1174: (1) tile credit only for a record WAITING for its merged DRC (a measured FAIL or a DO_NOT_COUNT marker stays out);
(2) an empty answer of a host is a named failure, and a failed direct read puts the host in partial_hosts and the errors of the refresh."""
import os, sys, inspect
import pytest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import release_tree_plan as R  # noqa: E402

PENDING = {"name": "t", "retired": "MERGED-DRC-PENDING (no full merged-layout DRC PASS yet)"}
FAILED = {"name": "t", "retired": "KNOWN-DEFECT[C-MERGED-DRC] (full merged-layout DRC FAIL of this routed database)"}
DNC = {"name": "t", "retired": "DO_NOT_COUNT intel2:/x/ 2026-12-24 KNOWN-DEFECT[C-MERGED-DRC]: full merged-layout DRC FAILS", "known_defect": "C-MERGED-DRC"}
DNC_PENDING_TEXT = {"name": "t", "retired": "DO_NOT_COUNT intel2:/x/ 2026-12-24 waiting", "known_defect": "C-MERGED-DRC"}


def test_pending_record_gives_tile_credit():
    assert R.mgd_waiting(PENDING)


MID = {"name": "t", "retired": "DO_NOT_COUNT intel2:/x/ 2026-12-24 MERGED-DRC-PENDING (no full merged-layout DRC PASS yet)"}   # the phrase in the middle of a DNC text
LOWER = {"name": "t", "retired": "MERGED-DRC-PENDING (full merged-layout drc fail of this database)"}


@pytest.mark.parametrize("g", [FAILED, DNC, DNC_PENDING_TEXT, {"name": "t"}, {"retired": "MERGED-DRC-PENDING: full merged-layout DRC FAILS"}, MID, LOWER])
def test_failed_marked_or_unknown_gives_none(g):
    assert not R.mgd_waiting(g)


def test_refresh_uses_the_function_for_the_tile_records():
    src = inspect.getsource(R.refresh)
    assert "_mgd = mgd_waiting" in src and "tile_recs = recs +" in src


class Out:
    def __init__(self, rc=0, out="", err=""): self.returncode, self.stdout, self.stderr = rc, out, err


def test_empty_answer_of_a_scan_is_a_named_error_not_an_indexerror(monkeypatch):
    monkeypatch.setattr(R, "sh_ssh", lambda *a, **k: Out(0, "", "ssh: oops"))
    monkeypatch.setattr(R, "is_local_host", lambda h: False)
    with pytest.raises(RuntimeError, match="empty answer"):
        R.scan_host("epyc99")


def test_empty_answer_of_a_direct_read_is_a_named_error(monkeypatch):
    monkeypatch.setattr(R, "sh", lambda *a, **k: Out(0, "", "x"))
    monkeypatch.setattr(R, "expand_globs", lambda h, p: p)
    with pytest.raises(RuntimeError, match="empty answer"):
        R.read_direct("epyc99", ["/a/signoff.json"])


def test_failed_direct_host_is_recorded_and_its_last_read_kept(monkeypatch, tmp_path):
    R.DIRECT_FAILED.clear()
    monkeypatch.setattr(R, "CACHE", tmp_path / "c" / "cache.json")
    (tmp_path / "c").mkdir()
    (tmp_path / "c" / "direct_records.json").write_text('{"epyc99": [{"path": "/old", "scan_host": "epyc99"}], "ok": []}')
    monkeypatch.setattr(R, "direct_paths", lambda: {"epyc99": ["/a"], "ok": ["/b"]})
    monkeypatch.setattr(R, "read_direct", lambda h, ps: (_ for _ in ()).throw(RuntimeError("epyc99: empty answer")) if h == "epyc99" else [{"path": "/b", "scan_host": h}])
    logs = []
    out = R.direct_records(logs.append)
    assert {x["path"] for x in out} == {"/old", "/b"}                       # last read kept, the healthy host read
    assert list(R.DIRECT_FAILED) == ["epyc99"] and "empty answer" in R.DIRECT_FAILED["epyc99"]
    assert any("last read kept" in l for l in logs)


def test_refresh_turns_a_failed_direct_host_into_partial_and_an_error():
    src = inspect.getsource(R.refresh)
    assert "for h in sorted(DIRECT_FAILED):" in src and "PARTIAL.add(h); errs.append('DIRECT read %s failed" in src
    assert "DIRECT_FAILED.clear()" in src
