"""FLEET-R3 12-03 (QC-R5 export gaps): a compressed or missing file never stops the pull queue; an unindexed unit is not
compressed; an empty .partial blocks nothing; a relocated kit takes over its waiting unit"""
import argparse
import hashlib
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import auto_export as AE  # noqa: E402
import signed_compress as SC  # noqa: E402

HEAD = "die\telement\tkind\trecord\tdb\trtx_db\tsize\tsha256\tpack\tmeta\tstatus\tsrc\n"


def sha(b):
    return hashlib.sha256(b).hexdigest()


def unit(name, files):
    return dict(key=name, die="d", unit=name, element=name, kind="t", record="r" + name, odb_sha=sha(name.encode()), odb_size=1,
                src="s", mode="host", host="h", files=[], shas={f: sha(b) for f, b in files.items()}, lec={"v": 0})


def pull(tmp_path, monkeypatch, pending):
    real, reports = subprocess.run, []

    def run(cmd, *a, **k):
        if cmd[0] == "zstd":
            return real(cmd, *a, **k)
        text = json.dumps(pending) if "pending_rtx" in cmd[-1] else "[]"
        return subprocess.CompletedProcess(cmd, 0, text, "")
    monkeypatch.setattr(AE, "RTX_ROOT", str(tmp_path))
    monkeypatch.setattr(AE.subprocess, "run", run)
    monkeypatch.setattr(AE, "make_room", lambda: None)
    monkeypatch.setattr(AE, "legacy_record_shas", lambda: [])
    monkeypatch.setattr(AE, "lec_index_row", lambda u: "")
    monkeypatch.setattr(AE, "send_receipts", lambda hub, r: (reports.extend(r), r.clear()))
    assert AE.rtx_pull(argparse.Namespace(hub="hub")) == 0
    return {r["key"]: r for r in reports}


def test_compressed_and_missing_files_do_not_stop_the_queue(tmp_path, monkeypatch):
    (tmp_path / "INDEX.tsv").write_text(HEAD)
    body = b"DEF\n" * 1000
    for name in ("lost", "packed"):
        (tmp_path / "d" / name).mkdir(parents=True)
    (tmp_path / "d" / "packed" / "6_final.def").write_bytes(body)
    subprocess.run(["zstd", "-q", "--rm", str(tmp_path / "d" / "packed" / "6_final.def")], check=True)
    got = pull(tmp_path, monkeypatch, [unit("lost", {"constraint.sdc": b"x"}), unit("packed", {"6_final.def": body})])
    assert got["lost"]["ok"] is False and "constraint.sdc" in got["lost"]["err"]
    assert got["packed"]["ok"] is True
    assert "d/packed/6_final.odb" in (tmp_path / "INDEX.tsv").read_text()


def test_only_indexed_units_are_compressed(tmp_path):
    for name in ("done", "waiting"):
        (tmp_path / "d" / name).mkdir(parents=True)
        (tmp_path / "d" / name / "6_final.def").write_bytes(b"x" * 100)
    (tmp_path / "INDEX.tsv").write_text(HEAD + "d\te\tt\tr\t\t/store/d/done/6_final.odb\t1\ts\n")
    assert SC.candidates(str(tmp_path), 10, 0, now=1e12) == [str(tmp_path / "d" / "done" / "6_final.def")]


def test_empty_partial_is_not_a_started_transfer(tmp_path):
    part = tmp_path / "u.partial"
    assert not AE.pull_started(str(part))
    part.mkdir()
    assert not AE.pull_started(str(part))
    (part / "f").write_text("x")
    assert AE.pull_started(str(part))


def test_relocated_kit_takes_over_the_waiting_unit(monkeypatch):
    shas = {"6_final.odb": "o", "signoff.json": "s"}
    old = dict(state="meta", odb_sha="o", shas=dict(shas), host="h1", files=[["/old", "6_final.odb"]], signoff="/old/signoff.json")
    new = dict(host="h2", odb="/new/6_final.odb", files=[("/new", "6_final.odb")], signoff="/new/signoff.json")
    gone = {"v": True}
    monkeypatch.setattr(AE, "probe", lambda h, m, a, timeout=0: [{p: [None, "gone"] if gone["v"] else ["o", 1] for p in a["paths"]}])
    L = dict(units={"k": old})
    assert not AE.repoint_relocated(L, new, dict(shas, **{"signoff.json": "other"}))      # other bytes: never
    gone["v"] = False
    assert not AE.repoint_relocated(L, new, shas)                                        # old copy still readable
    gone["v"] = True
    assert AE.repoint_relocated(L, new, shas) and old["host"] == "h2" and old["signoff"] == "/new/signoff.json"


def test_existing_small_first_copy_resumes_pending_bulk(tmp_path, monkeypatch):
    (tmp_path / "INDEX.tsv").write_text(HEAD)
    dest = tmp_path / "d" / "resume"
    dest.mkdir(parents=True)
    (dest / "signoff.json").write_bytes(b"record")
    u = unit("resume", {"signoff.json": b"record", "6_final.odb": b"database"})
    u["files"] = [["/source", "signoff.json"], ["/source", "6_final.odb"]]
    def bulk(host, source, files, destination, **kw):          # copy_bulk(..., tries=N) since the kit binding group (TOOLFIX-E)
        assert (host, source, files) == ("h", "/source", ["6_final.odb"])
        (Path(destination) / files[0]).write_bytes(b"database")
        return ""
    monkeypatch.setattr(AE, "SMALL_FIRST", True)
    monkeypatch.setattr(AE, "copy_bulk", bulk)
    receipts = pull(tmp_path, monkeypatch, [u])
    assert receipts["resume"]["ok"]
    assert (dest / "6_final.odb").read_bytes() == b"database"


def test_send_receipts_keeps_worker_arrivals_during_send(monkeypatch):
    reports = [dict(key="first", ok=True)]
    arrivals = dict(key="second", ok=True)

    def ssh(cmd, *, input, **kw):
        assert json.loads(input) == {"key": "first", "ok": True}
        assert "rtx_done.jsonl.lock" in cmd[-1]
        reports.append(arrivals)
        return subprocess.CompletedProcess(cmd, 0)

    monkeypatch.setattr(AE.subprocess, "run", ssh)
    AE.send_receipts("hub", reports)
    assert reports == [arrivals]


def test_finish_retries_its_batch_without_losing_arrivals(tmp_path, monkeypatch):
    def entry(name):
        return unit(name, {}) | dict(state="meta", signoff="/record", via="spool")

    ledger = dict(units={name: entry(name) for name in ("first", "second")})
    inbox = tmp_path / "rtx_done.jsonl"
    inbox.write_text(json.dumps(dict(key="first", ok=True)) + "\n")
    attempts = []

    def append(row, odb_sha, record=None):
        attempts.append(odb_sha)
        if len(attempts) == 1:
            # The producer has a fresh inbox while the previous batch is
            # waiting on archive IO.
            assert not inbox.exists()
            inbox.write_text(json.dumps(dict(key="second", ok=True)) + "\n")
            raise OSError("transient archive failure")
        return True

    for method in ("save_ledger", "post", "probe"):
        monkeypatch.setattr(AE, method, lambda *a: None)
    monkeypatch.setattr(AE, "STATE", str(tmp_path))
    monkeypatch.setattr(AE, "append_agi_index", append)
    monkeypatch.setattr(AE, "queue_view_packs", lambda *a: False)
    AE.finish(ledger, set())
    assert ledger["units"]["first"]["state"] == "meta"
    AE.finish(ledger, set())
    assert ledger["units"]["first"]["state"] == "done"
    assert ledger["units"]["second"]["state"] == "meta"
    assert inbox.exists()
    AE.finish(ledger, set())
    assert ledger["units"]["second"]["state"] == "done"
