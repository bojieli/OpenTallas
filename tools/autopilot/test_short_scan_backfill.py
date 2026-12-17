import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import hub_coord
import short_scan_backfill as B


def item(die, rec, sha, signed=True, plan="current", basis="UNVERIFIED", routed=True):
    return dict(die=die, record=rec, odb_sha256=sha, signed_off=signed, plan=plan, short_basis=basis, routed=routed)


def test_queue_is_unique_ordered_and_only_current_unverified():
    items = [item("qwen_kvsys", "r1", "a" * 64), item("s81", "r2", "b" * 64), item("s81", "r3", "b" * 64),
             item("hbm", "r4", "c" * 64), item("s81", "r5", "d" * 64, plan="any"), item("s81", "r6", "e" * 64, basis="RECORD-SCAN"),
             item("s81", "r7", "f" * 64, routed=False), item("qwen_compute", "r8", "1" * 64)]
    rows = {("r2", "b" * 64): dict(rtx_db="/x/6_final.odb", size="5")}
    q = B.queue(items, rows)
    assert [x["die"] for x in q] == ["s81", "qwen_compute", "hbm", "qwen_kvsys"]
    assert len(q[0]["records"]) == 2 and q[0]["size"] == 5
    assert B.queue(items, rows, done={"b" * 64})[0]["die"] == "qwen_compute"


def test_plan_launches_nothing(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(B.T, "classify_all", lambda *a: [item("s81", "r2", "b" * 64)])
    idx = tmp_path / "i.json"
    idx.write_text('{"agidock_index_tsv": "die\\telement\\trecord\\tsha256\\ts81\\tx\\tr2\\t' + "b" * 64 + '"}')
    (tmp_path / "lanes").mkdir()
    monkeypatch.setenv(hub_coord.NONHUB_ENV, "1")   # PUBLISH-PATH-TRUTH 12-16: a throwaway tree, said deliberately
    for n in hub_coord.REQUIRED_LEDGERS:
        (tmp_path / "lanes" / n).parent.mkdir(parents=True, exist_ok=True)
        (tmp_path / "lanes" / n).write_text("# seeded by the test\n")
    called = []
    monkeypatch.setattr(B, "scan_one", lambda *a: called.append(1))
    assert B.main(["--plan", "--index", str(idx), "--cache", "x", "--coord", str(tmp_path)]) == 0
    assert not called and "plan only" in capsys.readouterr().out
