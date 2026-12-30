"""COORD 26 Dec: a finished stage-1 route held on two hosts counts ROUTED only.  Every test drives the real reader (HOST_PY, run here as two "hosts" with their
own directories) and the real classify_record; a missing second copy, a sha mismatch and a record without a finished route must not count."""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import routed_tier as T
import host_held_stage1 as HS
import count_hourly as CH
import stage1_tally as S

KINDS = HS.KINDS


def sha(b):
    return hashlib.sha256(b).hexdigest()


SCAN = {"verdict": "PASS", "shorts": 0, "scanner_version": 3, "block_pin_shapes": 12}


def record(db, **kw):
    d = dict(name="x", verdict="NOT SIGNED", inputs={"odb_sha256": db}, generated="2026-12-26T10:00:00+00:00", route={"drc": 0},
             checks={"drc": {"count": 0, "source": "5_2_route.json"}, "short_scan": dict(SCAN, odb_sha256=db)},
             pg_connectivity={"verdict": "PASS"})
    d.update(kw)
    return d


def make(tmp_path, rec_kw=None, **change):
    """two copies on disk and the ledger row; change: column -> value"""
    files = {"db": b"odb bytes", "def": b"def bytes", "sdc": b"sdc bytes"}
    files["record"] = json.dumps(record(sha(files["db"]), **(rec_kw or {}))).encode()
    row = dict(die="s81", unit="x", host1="alpha", host2="beta", added_utc="2026-12-26T10:00:00Z", reason="agidock full")
    for n, h in (("1", "alpha"), ("2", "beta")):
        (tmp_path / h).mkdir(parents=True, exist_ok=True)
        for k in KINDS:
            p = tmp_path / h / (k + HS.SUFFIX[k])
            p.write_bytes(files[k])
            row["%s_path%s" % (k, n)] = str(p)
            row["%s_sha256" % k] = sha(files[k])
    row.update(change)
    return row


def runner(down=(), machines=None):
    def run(host, payload):
        if host in down:
            return None
        r = subprocess.run([sys.executable, "-I", "-c", HS.HOST_PY], input=json.dumps(payload), capture_output=True, text=True, check=True)
        a = json.loads(r.stdout)
        a["machine"] = (machines or {}).get(host, "machine-of-" + host)
        return a
    return run


def line(row):
    return "\t".join(row[c] for c in HS.COLUMNS) + "\n"


def count(tmp_path, monkeypatch, row, run=None, cache="cache.json", index=()):
    """-> (the STORE rows of classify_all, the tally row of the unit)"""
    coord = tmp_path / "coord"
    (coord / "lanes").mkdir(parents=True, exist_ok=True)
    (coord / "lanes" / "HOST-HELD-STAGE1.tsv").write_text("\t".join(HS.COLUMNS) + "\n" + line(row))
    monkeypatch.setattr(CH, "LEDGER", tmp_path / "no-ledger.json")
    monkeypatch.setattr(HS, "run_host", run or runner())
    monkeypatch.setenv("OT_HOSTHELD_CACHE", str(tmp_path / cache))
    idx = tmp_path / "idx.json"
    idx.write_text(json.dumps({"agidock_index_tsv": "\n".join(["die\telement\tkind\trecord\tdb\trtx_db\tsize\tsha256\tpack\tmeta\tstatus\tsrc"]
                                                             + ["%s\t%s\tt\t%s\t\t\t9\t%s\t\t\t\t" % (d, e, "e" * 64, h) for d, e, h in index])}))
    out = [c for c in T.classify_all(idx, coord) if c.get("source") == "STORE"]
    monkeypatch.setattr(S, "plan_units", lambda c: {"s81": {"x": {"names": ["x"], "kind": "type", "signed": False, "composed": False, "unmatched": False}}})
    for c in out:
        c["plan"] = "current"
    rows = S.tally(out, {"plans": {}})
    S.tally_marks.apply(rows, coord / "lanes")                  # the publish step: the label must survive it
    t = [r for r in rows if r["unit"] == "x"][0]
    return out, t


def test_two_good_copies_count_routed_and_never_signed(tmp_path, monkeypatch):
    out, t = count(tmp_path, monkeypatch, make(tmp_path))
    assert len(out) == 1 and out[0]["routed"] is True and not out[0]["signed_off"]
    assert out[0]["archive_pending"] == HS.LABEL % ("alpha", "beta")
    assert t["stage1"] == "yes" and t["signed"] == "no" and t["archive_pending"].endswith("archive owed)")


def test_a_signed_verdict_is_still_only_routed(tmp_path, monkeypatch):
    out, t = count(tmp_path, monkeypatch, make(tmp_path, rec_kw={"verdict": "SIGNED"}))
    assert t["stage1"] == "yes" and t["signed"] == "no" and not out[0]["signed_off"]


@pytest.mark.parametrize("kind", KINDS)
def test_a_missing_second_copy_does_not_count(tmp_path, monkeypatch, capsys, kind):
    row = make(tmp_path)
    Path(row["%s_path2" % kind]).unlink()
    out, t = count(tmp_path, monkeypatch, row)
    assert out == [] and t["stage1"] == "no"
    assert "%s copy 2 is not there" % kind in capsys.readouterr().err


@pytest.mark.parametrize("kind", KINDS)
def test_a_sha_mismatch_does_not_count(tmp_path, monkeypatch, capsys, kind):
    row = make(tmp_path)
    Path(row["%s_path2" % kind]).write_bytes(b"other bytes of the second copy")
    out, t = count(tmp_path, monkeypatch, row)
    assert out == [] and t["stage1"] == "no"
    assert "%s copy 2 has another sha256" % kind in capsys.readouterr().err


@pytest.mark.parametrize("kw", [
    {"route": {}, "checks": {"short_scan": SCAN}},                                  # no detailed-route count at all
    {"route": {"drc": 0}, "checks": {"drc": {"count": 0, "source": "global route"}, "short_scan": SCAN}},
    {"checks": {"drc": {"count": 0, "source": "5_2_route.json"}}},                                               # no short scan
])
def test_a_record_that_is_not_route_complete_does_not_count(tmp_path, monkeypatch, kw):
    out, t = count(tmp_path, monkeypatch, make(tmp_path, rec_kw=kw))
    assert len(out) == 1 and out[0]["routed"] is False and not out[0].get("archive_pending")
    assert t["stage1"] == "no"


def test_one_machine_twice_and_a_record_of_another_database_do_not_count(tmp_path, monkeypatch):
    out, t = count(tmp_path, monkeypatch, make(tmp_path), run=runner(machines={"alpha": "m", "beta": "m"}))
    assert out == [] and t["stage1"] == "no"
    d = tmp_path / "b"
    d.mkdir()
    out, t = count(d, monkeypatch, make(d, rec_kw={"inputs": {"odb_sha256": "f" * 64}}))
    assert out == [] and t["stage1"] == "no"


def test_a_silent_host_is_covered_by_the_last_read_only(tmp_path, monkeypatch):
    row = make(tmp_path)
    out, t = count(tmp_path, monkeypatch, row, run=runner(down=("beta",)), cache="none.json")
    assert out == [] and t["stage1"] == "no"
    count(tmp_path, monkeypatch, row)
    out, t = count(tmp_path, monkeypatch, row, run=runner(down=("beta",)))
    assert t["stage1"] == "yes"
    held, refused = HS.verify([dict(row, _cells=len(HS.COLUMNS))], tmp_path / "cache.json", run=runner(down=("beta",)), now=10 ** 10)
    assert not held and refused


@pytest.mark.parametrize("kind", KINDS)
def test_a_copy_seen_gone_does_not_come_back_from_the_cache(tmp_path, monkeypatch, kind):
    row = make(tmp_path)
    assert count(tmp_path, monkeypatch, row)[1]["stage1"] == "yes"
    Path(row["%s_path2" % kind]).unlink()
    assert count(tmp_path, monkeypatch, row)[1]["stage1"] == "no"                              # the host answers: gone
    assert count(tmp_path, monkeypatch, row, run=runner(down=("beta",)))[1]["stage1"] == "no"  # and stays gone when it is silent


@pytest.mark.parametrize("kind", ["def", "sdc"])
def test_def_and_sdc_are_not_the_database_file(tmp_path, monkeypatch, capsys, kind):
    row = make(tmp_path)
    for n in "12":
        row["%s_path%s" % (kind, n)] = row["db_path" + n]
    row["%s_sha256" % kind] = row["db_sha256"]
    out, t = count(tmp_path, monkeypatch, row)
    assert out == [] and t["stage1"] == "no" and "four different files" in capsys.readouterr().err
    d = tmp_path / "copy"                                                                      # a second path of the database bytes is no DEF either
    d.mkdir()
    row = make(d)
    for n in "12":
        p = Path(row["%s_path%s" % (kind, n)])
        p.write_bytes(Path(row["db_path" + n]).read_bytes())
    row["%s_sha256" % kind] = row["db_sha256"]
    out, t = count(d, monkeypatch, row)
    assert out == [] and t["stage1"] == "no" and "four different files" in capsys.readouterr().err


@pytest.mark.parametrize("host", ["alpha", "beta"])
def test_an_empty_machine_id_on_either_host_does_not_count(tmp_path, monkeypatch, host):
    out, t = count(tmp_path, monkeypatch, make(tmp_path), run=runner(machines={host: ""}))
    assert out == [] and t["stage1"] == "no"


@pytest.mark.parametrize("die, unit", [("audit", "x"), ("s81", "another_unit"), ("qwen_kvsys", "x")])
def test_an_index_row_of_another_die_or_unit_does_not_hide_the_held_row(tmp_path, monkeypatch, die, unit):
    row = make(tmp_path)
    out, t = count(tmp_path, monkeypatch, row, index=[(die, unit, row["db_sha256"])])
    assert [c["element"] for c in out] == ["x"] and t["stage1"] == "yes"


@pytest.mark.parametrize("die", ["s81", "S81"])
def test_an_index_row_of_the_same_die_and_unit_takes_precedence(tmp_path, monkeypatch, die):
    row = make(tmp_path)
    out, t = count(tmp_path, monkeypatch, row, index=[(die, "x", row["db_sha256"])])
    assert out == []
