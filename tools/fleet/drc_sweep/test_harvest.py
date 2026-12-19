"""harvest.py: a unit re-swept on a repaired database is harvested again (keyed by unit + sha), the post-repair result wins."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import harvest as H  # noqa: E402

PRE = "a" * 64
POST = "b" * 64


def row(u, sha, real, host="h1"):
    return "\t".join([u, sha, "OK", str(real), "100", "2026-12-18T00:00:00", "1", "64", "final", "", host])


def fake_host(results):
    """results: {(host, unit): result dict} -> a fetch() that writes that result.json"""
    def fetch(host, unit, dest):
        r = results.get((host, unit))
        if r is None:
            return False
        Path(dest, "result.json").write_text(json.dumps(r))
        Path(dest, "run.log").write_text("log\n")
        return True
    return fetch


def test_post_repair_result_is_harvested_after_a_pre_repair_one(tmp_path):
    pushed = []
    (tmp_path / "results.tsv").write_text(row("u", PRE, 8) + "\n")
    host = {("h1", "u"): {"odb_sha256": PRE, "by_rule": {"x": 8}, "real_first": [{"rule": "Old", "layer": "M2"}]}}
    assert H.harvest_once(str(tmp_path), fetch=fake_host(host), push=lambda u, s, d: pushed.append((u, s))) == [("u", PRE)]
    # repaired database swept again: the host dir now holds the new result
    (tmp_path / "results.tsv").write_text(row("u", PRE, 8) + "\n" + row("u", POST, 2) + "\n")
    host[("h1", "u")] = {"odb_sha256": POST, "by_rule": {"y": 2}, "real_first": [{"rule": "New", "layer": "M3"}]}
    got = H.harvest_once(str(tmp_path), fetch=fake_host(host), push=lambda u, s, d: pushed.append((u, s)))
    assert got == [("u", POST)], "a unit-keyed done-set would skip the repaired database"
    latest = json.loads((tmp_path / "res" / "u" / "result.json").read_text())
    assert latest["odb_sha256"] == POST, "res/<unit>/result.json must hold the post-repair result"
    marks = [ln.split("\t") for ln in (tmp_path / "results_markers.tsv").read_text().splitlines()]
    assert [(m[0], m[1], m[2]) for m in marks] == [("u", PRE, "8"), ("u", POST, "2")]
    assert pushed == [("u", PRE), ("u", POST)]


def test_a_stale_host_result_is_never_filed_under_the_new_sha(tmp_path):
    (tmp_path / "results.tsv").write_text(row("u", POST, 2) + "\n")
    host = {("h1", "u"): {"odb_sha256": PRE, "real_first": []}}     # host still holds the pre-repair result
    logs = []
    assert H.harvest_once(str(tmp_path), fetch=fake_host(host), push=lambda *a: None, log=logs.append) == []
    assert "SHA MISMATCH" in logs[0]
    assert not (tmp_path / "results_markers.tsv").exists()


def test_real_zero_and_cut_rows_are_not_harvested(tmp_path):
    # real 0, then a last row whose newline never landed (a write cut at its very end: every field looks complete)
    (tmp_path / "results.tsv").write_text(row("z", PRE, 0) + "\n" + row("u", POST, 12))
    host = {("h1", "z"): {"odb_sha256": PRE}, ("h1", "u"): {"odb_sha256": POST}}
    assert H.harvest_once(str(tmp_path), fetch=fake_host(host), push=lambda *a: None) == []


def test_harvested_pairs_are_not_fetched_twice(tmp_path):
    (tmp_path / "results.tsv").write_text(row("u", POST, 2) + "\n")
    calls = []

    def fetch(host, unit, dest):
        calls.append(unit)
        Path(dest, "result.json").write_text(json.dumps({"odb_sha256": POST}))
        Path(dest, "run.log").write_text("")
        return True
    H.harvest_once(str(tmp_path), fetch=fetch, push=lambda *a: None)
    H.harvest_once(str(tmp_path), fetch=fetch, push=lambda *a: None)
    assert calls == ["u"]
