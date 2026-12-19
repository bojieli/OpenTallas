"""CLOSURE-DRC tooling d: repair_ledger.py lists repaired databases that are clean (drc_truth real 0, short 0) but not credited.  Read-only on the tally.
    python3 -m pytest -q tools/autopilot/test_repair_ledger.py"""
import json
import os
import sys
import time

import pytest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import repair_ledger as R  # noqa: E402
import stage1_tally as S  # noqa: E402
from test_stage1_tally import CACHE, by_unit, item, seed_required_ledgers  # noqa: E402

H = lambda c: c * 64
NOW = 1_800_000_000.0
DAY = 86400
BASE = dict(u_wait=H("1"), u_cred=H("2"), u_stale=H("3"))
DB = dict(u_wait=H("a"), u_cred=H("b"), u_stale=H("c"))
THIRD = H("9")
HEAD = "die\tunit\tkind\tstage1\tbasis\tsigned\toutline\trecord\todb_sha256\n"


def tally(coord, counted):
    """a tally whose odb_sha256 is the 9th column, one QC row per unit"""
    lanes = coord / "lanes"
    lanes.mkdir(parents=True, exist_ok=True)
    (lanes / "STAGE1-TALLY.tsv").write_text("# t\n" + HEAD + "".join("QC\t%s\tk\tyes\tb\tyes\t\t%s\t%s\n" % (u, H("0"), s) for u, s in counted.items()))


def evid(tmp_path, unit, db=None, real=0, shorts=0):
    d = tmp_path / "ev" / unit
    d.mkdir(parents=True, exist_ok=True)
    (d / "result.json").write_text(json.dumps({"odb_sha256": db or DB[unit], "real_candidates": real}))
    (d / "short.json").write_text(json.dumps({"shorts": shorts}))
    return d / "result.json", d / "short.json"


def add(tmp_path, unit, base=None, db=None, truth=None, short=None, now=NOW, short_odb=None, image="img1"):
    t, s = (truth, short) if truth else evid(tmp_path, unit)
    return R.add(tmp_path, "QC", unit, db or DB[unit], base or BASE[unit], "epyc14", "/h/%s/6_final.odb" % unit, t, s, "LANE", short_odb=short_odb or db or DB[unit], image=image, now=now)


def test_add_stores_the_row_hashes_and_image(tmp_path):
    tally(tmp_path, BASE)
    r = add(tmp_path, "u_wait")
    t, s = evid(tmp_path, "u_wait")
    assert r["truth_sha256"] == R.sha_of(t) and r["short_sha256"] == R.sha_of(s) and r["image_id"] == "img1" and r["short_odb_sha256"] == DB["u_wait"]
    assert add(tmp_path, "u_cred", image=None)["image_id"] == "image-unrecorded"          # said in the row, never silently blank
    assert [x["unit"] for x in R.read_rows(tmp_path)] == ["u_wait", "u_cred"]
    with pytest.raises(ValueError, match="exists already"):
        add(tmp_path, "u_wait")


def test_add_refuses_real_candidates_1(tmp_path):
    tally(tmp_path, BASE)
    t, s = evid(tmp_path, "u_wait", real=1)
    with pytest.raises(ValueError, match="real_candidates"):
        add(tmp_path, "u_wait", truth=t, short=s)
    assert R.read_rows(tmp_path) == []


def test_add_refuses_a_result_naming_another_sha(tmp_path):
    tally(tmp_path, BASE)
    t, s = evid(tmp_path, "u_wait", db=H("e"))
    with pytest.raises(ValueError, match="another database"):
        add(tmp_path, "u_wait", truth=t, short=s)
    assert R.read_rows(tmp_path) == []


def test_add_refuses_shorts_1(tmp_path):
    tally(tmp_path, BASE)
    t, s = evid(tmp_path, "u_wait", shorts=1)
    with pytest.raises(ValueError, match="shorts"):
        add(tmp_path, "u_wait", truth=t, short=s)
    assert R.read_rows(tmp_path) == []


def test_add_refuses_a_base_that_is_not_the_counted_sha(tmp_path):
    tally(tmp_path, BASE)
    with pytest.raises(ValueError, match="not the counted sha"):
        add(tmp_path, "u_wait", base=THIRD)
    assert R.read_rows(tmp_path) == []


def fixture(tmp_path):
    """3 rows: u_wait added 6 days ago and still counted on its base; u_cred whose db the tally now counts; u_stale whose unit moved to a third sha"""
    tally(tmp_path, BASE)
    for u in BASE:
        add(tmp_path, u, now=NOW - 6 * DAY)
    tally(tmp_path, dict(BASE, u_cred=DB["u_cred"], u_stale=THIRD))


def test_list_splits_waiting_stale_and_credited_and_counts_all_three(tmp_path):
    fixture(tmp_path)
    waiting, stale, credited = R.classify(tmp_path, R.read_rows(tmp_path))
    assert (len(waiting), len(stale), len(credited)) == (1, 1, 1)                  # the denominator: 3 rows, 1 + 1 + 1
    assert [r["unit"] for r in waiting] == ["u_wait"] and [r["unit"] for r in stale] == ["u_stale"] and [r["unit"] for r in credited] == ["u_cred"]
    text, n, _ = R.list_text(tmp_path, now=NOW)
    main, _, rest = text.partition("STALE")
    assert "u_wait" in main and DB["u_wait"][:12] in main and "6.0" in main
    assert "u_stale" in rest and "u_wait" not in rest
    assert "u_cred" not in text                                                    # credited: nowhere
    assert text.splitlines()[0] == "REPAIRED, NOT CREDITED: 1 waiting, 1 stale, 1 credited (dropped)" and n == 1


def test_older_than_exits_1_only_for_a_row_that_old(tmp_path, monkeypatch, capsys):
    monkeypatch.setenv("COUNT_COORD", str(tmp_path))
    monkeypatch.setenv("COUNT_COORD_ALLOW_NONHUB", "1")
    fixture(tmp_path)
    monkeypatch.setattr(time, "time", lambda: NOW)
    assert R.main(["list", "--coord", str(tmp_path), "--older-than", "2d", "--index", str(tmp_path / "none")]) == 1
    assert R.main(["list", "--coord", str(tmp_path), "--older-than", "7d", "--index", str(tmp_path / "none")]) == 0
    assert R.main(["list", "--coord", str(tmp_path), "--index", str(tmp_path / "none")]) == 0
    capsys.readouterr()


def test_list_writes_nothing(tmp_path):
    fixture(tmp_path)
    before = {p: p.read_bytes() for p in tmp_path.rglob("*") if p.is_file()}
    R.list_text(tmp_path, now=NOW)
    R.summary_line(tmp_path, now=NOW)
    assert {p: p.read_bytes() for p in tmp_path.rglob("*") if p.is_file()} == before


def test_steps_come_from_files(tmp_path):
    fixture(tmp_path)
    row = next(r for r in R.read_rows(tmp_path) if r["unit"] == "u_wait")
    assert R.steps_of(tmp_path, row) == ["drc_truth", "short"]
    d = tmp_path / "ev" / "u_wait"
    (d / "route_binding.json").write_text(json.dumps({"entries": [{"odb_sha256": H("f")}]}))
    assert "route_bind" not in R.steps_of(tmp_path, row)                           # another database's receipt is not this one's
    (d / "route_binding.json").write_text(json.dumps({"entries": [{"odb_sha256": DB["u_wait"]}]}))
    (d / "signoff.json").write_text(json.dumps({"inputs": {"odb_sha256": DB["u_wait"]}}))
    idx = tmp_path / "idx.json"
    idx.write_text(json.dumps({"agidock_index_tsv": "die\telement\trecord\tsha256\nqwen_compute\tu_wait\t%s\t%s\n" % (H("5"), DB["u_wait"])}))
    ev = tmp_path / "lanes" / "evidence" / "SIGNED-DRC-SWEEP2"
    ev.mkdir(parents=True)
    (ev / "results.tsv").write_text("u_wait\t%s\tOK\t0\t1\n" % DB["u_wait"])
    (tmp_path / "lanes" / "SWAP-ALLOWED.tsv").write_text("QC\tu_wait\t%s\tgate text lanes/x/y\n" % H("5"))
    assert R.steps_of(tmp_path, row, index=idx) == list(R.STEPS)
    assert "swap-allowed" in R.list_text(tmp_path, now=NOW, index=idx)[0]


def test_a_malformed_ledger_is_an_error_not_an_empty_list(tmp_path):
    tally(tmp_path, BASE)
    (tmp_path / "lanes" / R.NAME).write_text("QC\tu_wait\tshort\n")
    with pytest.raises(ValueError):
        R.read_rows(tmp_path)
    assert "UNREADABLE" in R.summary_line(tmp_path, now=NOW)


def test_full_publish_path_prints_the_line_with_a_row(tmp_path):
    """fleet rule 12-16: the real stage1_tally publish, with a row of this class in the ledger"""
    seed_required_ledgers(tmp_path)
    cache = tmp_path / "c.json"
    cache.write_text(json.dumps(CACHE))
    sha = {u: c * 64 for u, c in (("mod_d", "a"), ("core_x", "b"), ("b", "c"), ("c", "d"))}
    items = [item("mod_d", src="x:/ECTLK/q3__302.4x172.8/signoff.json", odb_sha256=sha["mod_d"]), item("core_x", odb_sha256=sha["core_x"]),
             item("b", odb_sha256=sha["b"]), item("c", odb_sha256=sha["c"])]
    rows = by_unit(S.write(items, cache, tmp_path, "now"))
    mod = rows["d"]
    assert (mod["die"], mod["odb_sha256"]) == ("KV", sha["mod_d"])
    summary = lambda: (tmp_path / "lanes" / "STAGE1-SUMMARY.txt").read_text().split("\n", 1)[1]            # line 1 stays the NET line
    assert summary().startswith("REPAIRED, NOT CREDITED: 0 (oldest 0 days)\n")
    t, s = evid(tmp_path, "d", db=H("e"))
    R.add(tmp_path, "KV", "d", H("e"), sha["mod_d"], "epyc14", "/h/mod_d/6_final.odb", t, s, "LANE", short_odb=H("e"), now=time.time() - 3 * DAY)
    S.write(items, cache, tmp_path, "now")                                          # the unit is still counted on its base: one waiting row
    assert summary().startswith("REPAIRED, NOT CREDITED: 1 (oldest 3 days)\n")
    items[0]["odb_sha256"] = H("e")                                                 # the repaired database is counted: the row drops out
    S.write(items, cache, tmp_path, "now")
    assert summary().startswith("REPAIRED, NOT CREDITED: 0 (oldest 0 days)\n")


def test_add_refuses_a_missing_or_other_short_scan_database(tmp_path):
    tally(tmp_path, BASE)
    with pytest.raises(ValueError, match="short scan was run on another database"):
        add(tmp_path, "u_wait", short_odb=H("e"))
    t, sh = evid(tmp_path, "u_wait")
    with pytest.raises(ValueError, match="--short-odb-sha"):
        R.add(tmp_path, "QC", "u_wait", DB["u_wait"], BASE["u_wait"], "h", "p", t, sh, "L", short_odb=None)
    with pytest.raises(SystemExit):                                                              # the CLI requires the flag
        R.main(["add", "--coord", str(tmp_path), "--die", "QC", "--unit", "u_wait", "--db", DB["u_wait"], "--base", BASE["u_wait"], "--host", "h", "--path", "p",
                "--truth", str(t), "--short", str(sh), "--lane", "L"])
    assert R.read_rows(tmp_path) == []


@pytest.mark.parametrize("bad", [-1, True, False, 1.0, "0", None])
def test_add_refuses_a_negative_boolean_or_non_int_real_candidates(tmp_path, bad):
    tally(tmp_path, BASE)
    t, s = evid(tmp_path, "u_wait")
    t.write_text(json.dumps({"odb_sha256": DB["u_wait"], "real_candidates": bad}))
    with pytest.raises(ValueError, match="real_candidates"):
        add(tmp_path, "u_wait", truth=t, short=s)
    assert R.read_rows(tmp_path) == []


@pytest.mark.parametrize("bad", [-1, True, 1.0, "0"])
def test_add_refuses_non_int_shorts(tmp_path, bad):
    tally(tmp_path, BASE)
    t, s = evid(tmp_path, "u_wait")
    s.write_text(json.dumps({"shorts": bad}))
    with pytest.raises(ValueError, match="shorts"):
        add(tmp_path, "u_wait", truth=t, short=s)


def test_add_refuses_to_append_to_a_torn_ledger(tmp_path):
    tally(tmp_path, BASE)
    add(tmp_path, "u_wait")
    p = tmp_path / "lanes" / R.NAME
    p.write_text(p.read_text().rstrip("\n"))                                       # the last row lost its newline
    before = p.read_bytes()
    with pytest.raises(ValueError, match="torn"):
        add(tmp_path, "u_cred")
    assert p.read_bytes() == before


def _row(**over):
    r = dict(time="2026-12-10T00:00:00Z", die="QC", unit="u_wait", db=DB["u_wait"], base=BASE["u_wait"], host="h", path="/p", truth="t", truth_sha256=H("0"),
             short="s", short_sha256=H("0"), short_odb_sha256=DB["u_wait"], image_id="i", lane="L")
    r.update(over)
    return "\t".join(r[c] for c in R.COLS) + "\n"


@pytest.mark.parametrize("name,content", [
    ("bad time", lambda: _row(time="yesterday")),
    ("empty time", lambda: _row(time="")),
    ("torn line", lambda: _row()[:40]),
    ("binary bytes", lambda: b"\xff\xfe\x00\x81" + _row().encode()),
    ("missing file", lambda: None),
    ("ledger is a directory", lambda: "DIR"),
])
def test_a_bad_ledger_never_fails_or_changes_the_real_publish(tmp_path, name, content):
    """the real stage1_tally publish with each kind of damaged ledger: it publishes, the count is the same as with no ledger, the line says UNREADABLE (missing: 0)"""
    seed_required_ledgers(tmp_path)
    cache = tmp_path / "c.json"
    cache.write_text(json.dumps(CACHE))
    sha = {u: c * 64 for u, c in (("mod_d", "a"), ("core_x", "b"), ("b", "c"), ("c", "d"))}
    items = [item("mod_d", src="x:/ECTLK/q3__302.4x172.8/signoff.json", odb_sha256=sha["mod_d"]), item("core_x", odb_sha256=sha["core_x"]),
             item("b", odb_sha256=sha["b"]), item("c", odb_sha256=sha["c"])]
    want = [(r["unit"], r["stage1"], r["odb_sha256"]) for r in S.write(items, cache, tmp_path, "now")]
    body = content()
    if body == "DIR":
        (tmp_path / "lanes" / R.NAME).mkdir()
    elif body is not None:
        (tmp_path / "lanes" / R.NAME).write_bytes(body if isinstance(body, bytes) else body.encode())
    rows = S.write(items, cache, tmp_path, "now")
    assert [(r["unit"], r["stage1"], r["odb_sha256"]) for r in rows] == want
    line = (tmp_path / "lanes" / "STAGE1-SUMMARY.txt").read_text().split("\n")[1]
    assert line.startswith("REPAIRED, NOT CREDITED: " + ("0 (oldest" if body is None else "UNREADABLE")), line
    assert "UNREADABLE" in R.summary_line(tmp_path) or body is None
