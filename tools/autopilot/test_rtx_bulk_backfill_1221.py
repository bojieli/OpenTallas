"""TOOLFIX-K S5: the one-off backfill of `bulk_pending` for units exported before the rule (c1x, t72): a documented, dry-by-default two-step script."""
import hashlib
import json
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import auto_export as AE  # noqa: E402
import rtx_bulk_backfill as BF  # noqa: E402

ODB = b"ODB" * 1000
SHA = hashlib.sha256(ODB).hexdigest()


def unit(state="done", **kw):
    return dict(state=state, die="d", unit="u1", host="h", files=[["/k", "signoff.json"], ["/k", "6_final.odb"]], shas={"signoff.json": "a" * 64, "6_final.odb": SHA}, **kw)


def store(tmp_path, with_odb=False):
    dest = tmp_path / "rtx" / "d" / "u1"
    dest.mkdir(parents=True)
    (dest / "signoff.json").write_text("{}")
    if with_odb:
        (dest / "6_final.odb").write_bytes(ODB)
    return tmp_path / "rtx"


def test_scan_lists_done_units_whose_bulk_is_missing_in_the_store(tmp_path):
    root = store(tmp_path)
    L = {"units": {"k1": unit(), "k2": dict(unit(state="meta"), unit="u2"), "k3": dict(unit(bulk_pending=["6_final.odb"]), unit="u3")}}
    assert BF.scan(L, str(root)) == {"d/u1": ["6_final.odb"]}                  # meta: not done yet; u3: already pending; u2 has no dir


def test_scan_ignores_a_unit_whose_bulk_is_there_or_was_archived_and_recorded(tmp_path):
    root = store(tmp_path, with_odb=True)
    assert BF.scan({"units": {"k1": unit()}}, str(root)) == {}
    (root / "d" / "u1" / "6_final.odb").unlink()                               # moved to AGIdock by the local archiver, recorded as finished
    AE.mark_done(str(root / "d" / "u1"), "6_final.odb", SHA)
    assert BF.scan({"units": {"k1": unit()}}, str(root)) == {}


def state_dir(tmp_path, monkeypatch, L):
    st = tmp_path / "state"
    st.mkdir()
    (st / "ledger.json").write_text(json.dumps(L))
    monkeypatch.setattr(AE, "STATE", str(st))
    return st


def test_apply_is_dry_by_default_and_writes_nothing(tmp_path, monkeypatch, capsys):
    st = state_dir(tmp_path, monkeypatch, {"units": {"k1": unit()}})
    before = (st / "ledger.json").read_bytes()
    rows = BF.apply(str(st), {"d/u1": ["6_final.odb"]})
    assert rows == [("d/u1", ["6_final.odb"], True)] and (st / "ledger.json").read_bytes() == before and not (st / "pending_rtx.json").exists()


def test_apply_write_sets_bulk_pending_keeps_a_backup_and_lists_the_unit_in_pending_rtx(tmp_path, monkeypatch):
    st = state_dir(tmp_path, monkeypatch, {"units": {"k1": unit()}})
    BF.apply(str(st), {"d/u1": ["6_final.odb"]}, write=True)
    assert json.loads((st / "ledger.json").read_text())["units"]["k1"]["bulk_pending"] == ["6_final.odb"]
    assert [p["key"] for p in json.loads((st / "pending_rtx.json").read_text())] == ["k1"] and list(st.glob("ledger.json.bak-bulk-*"))


@pytest.mark.parametrize("why,L,scan", [
    ("unknown unit", {"units": {"k1": unit()}}, {"d/nope": ["6_final.odb"]}),
    ("not done", {"units": {"k1": unit(state="meta")}}, {"d/u1": ["6_final.odb"]}),
    ("name not a file of the unit", {"units": {"k1": unit()}}, {"d/u1": ["other.odb"]}),
    ("already pending", {"units": {"k1": unit(bulk_pending=["6_final.odb"])}}, {"d/u1": ["6_final.odb"]}),
    ("empty list", {"units": {"k1": unit()}}, {"d/u1": []}),
])
def test_apply_touches_only_what_the_ledger_confirms(tmp_path, monkeypatch, why, L, scan):
    st = state_dir(tmp_path, monkeypatch, L)
    before = (st / "ledger.json").read_bytes()
    rows = BF.apply(str(st), scan, write=True)
    assert [r[2] for r in rows] == [False] and (st / "ledger.json").read_bytes() == before


def test_a_running_drain_blocks_the_write(tmp_path, monkeypatch):
    import fcntl
    st = state_dir(tmp_path, monkeypatch, {"units": {"k1": unit()}})
    held = open(st / "drain.lock", "w")
    fcntl.flock(held, fcntl.LOCK_EX)
    with pytest.raises(SystemExit):
        BF.apply(str(st), {"d/u1": ["6_final.odb"]}, write=True)


def test_the_cli_scan_and_apply_round_trip(tmp_path, monkeypatch, capsys):
    root = store(tmp_path)
    st = state_dir(tmp_path, monkeypatch, {"units": {"k1": unit()}})
    assert BF.main(["scan", "--ledger", str(st / "ledger.json"), "--rtx-root", str(root)]) == 0
    scanned = tmp_path / "scan.json"
    scanned.write_text(capsys.readouterr().out)
    assert json.loads(scanned.read_text()) == {"d/u1": ["6_final.odb"]}
    assert BF.main(["apply", "--scan", str(scanned), "--state", str(st)]) == 0
    assert "WOULD SET d/u1" in capsys.readouterr().out
    assert BF.main(["apply", "--scan", str(scanned), "--state", str(st), "--write"]) == 0
    assert "SET d/u1" in capsys.readouterr().out and json.loads((st / "ledger.json").read_text())["units"]["k1"]["bulk_pending"] == ["6_final.odb"]
