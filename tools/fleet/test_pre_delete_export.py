import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pre_delete_export as P


def test_records_routed_db_and_signoff_then_caller_deletes(monkeypatch, tmp_path):
    monkeypatch.setenv("OT_PREDELETE_DIR", str(tmp_path / "state"))
    monkeypatch.setattr(P, "_enqueue", lambda so: True)
    t = tmp_path / "kit" / "results"; t.mkdir(parents=True)
    (t / "6_final.odb").write_bytes(b"x" * 10)
    (t / "signoff.json").write_text('{"verdict": "SIGNED"}')
    row = P.record(str(tmp_path / "kit"))
    assert row["routed_dbs"] == [["results/6_final.odb", 10]] or row["routed_dbs"] == [("results/6_final.odb", 10)]
    assert row["enqueued"] == 1 and len(row["signoffs"]) == 1
    assert os.path.isfile(str(tmp_path / "state" / "records" / row["signoffs"][0][:16] / "signoff.json"))
    assert json.loads(open(tmp_path / "state" / "log.jsonl").read())["path"].endswith("kit")


def test_nothing_to_record_and_never_raises(monkeypatch, tmp_path):
    monkeypatch.setenv("OT_PREDELETE_DIR", str(tmp_path / "state"))
    (tmp_path / "plain").mkdir()
    assert P.record(str(tmp_path / "plain")) is None
    assert P.record(str(tmp_path / "missing")) is None
