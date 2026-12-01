"""pytest: ADV-SINKBIN-AGE (report-only): sink bins older than the type's latest placed DB (C-TAP-LOAD / P-STALE-TABLE)."""
import datetime
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import adv_sinkbin_age as A  # noqa: E402

NOW = datetime.datetime(2026, 11, 27, tzinfo=datetime.timezone.utc)
D1104 = datetime.datetime(2026, 11, 4, tzinfo=datetime.timezone.utc).timestamp()
D1126 = datetime.datetime(2026, 11, 26, tzinfo=datetime.timezone.utc).timestamp()


def plan(*types):
    return {"partition_types": {t: {"outline_um": [100, 100], "clock": {"tap_mode": "density", "sink_bins_file": f"{t}.json"}} for t in types},
            "partitions": [{"name": f"p_{t}", "type": t} for t in types]}


def bins(tmp, name, **doc):
    (tmp / f"{name}.json").write_text(json.dumps(dict(bins=[[1, 1, 5]], **doc)))


def test_provenance_day_before_latest_placement_is_stale(tmp_path):
    bins(tmp_path, "A", source="DIE-QC-70 11-04 wave A attempt_4 3_place.odb all_registers")
    cache = {"placed_bins": {"A": {"ts": D1126, "kit": "h:A-route-x"}}}
    rows, s = A.census(plan("A"), str(tmp_path / "p.json"), str(tmp_path), cache=cache, kit_sinks={})
    assert rows[0]["verdict"] == "STALE" and rows[0]["basis"] == "provenance day"
    assert s["stale"] == 1 and s["stale_by_basis"] == {"provenance day": 1}
    out = A.findings(plan("A"), str(tmp_path / "p.json"), str(tmp_path), cache=cache, kit_sinks={})
    assert out[0].startswith("WARN ADV-SINKBIN-AGE A:") and "older than the type's latest placed DB" in out[0]
    assert "1 of 1 types" in out[-1] and "report-only" in out[-1]


def test_epoch_provenance_newer_than_placement_is_fresh(tmp_path):
    bins(tmp_path, "A", source="wave A kit A-route-h-1795235359", placed_kit="A")
    cache = {"placed_bins": {"A": {"ts": 1795235359 - 7200, "kit": "h:A-route-x"}}}
    rows, _ = A.census(plan("A"), str(tmp_path / "p.json"), str(tmp_path), cache=cache, kit_sinks={})
    assert rows[0]["verdict"] == "FRESH" and rows[0]["basis"] == "provenance epoch"


def test_same_day_placement_is_not_flagged_on_day_granular_stamp(tmp_path):
    bins(tmp_path, "A", source="wave 11-26 A")
    cache = {"placed_bins": {"A": {"ts": D1126 + 3600 * 14, "kit": "k"}}}
    rows, _ = A.census(plan("A"), str(tmp_path / "p.json"), str(tmp_path), cache=cache, kit_sinks={})
    assert rows[0]["verdict"] == "FRESH"


def test_doc_stamp_wins_and_kit_cts_mtime_counts(tmp_path):
    bins(tmp_path, "A", created=D1104, source="wave 11-26")
    rows, _ = A.census(plan("A"), str(tmp_path / "p.json"), str(tmp_path), cache={}, kit_sinks={"A": {"mtime": D1126}})
    assert rows[0]["verdict"] == "STALE" and rows[0]["basis"] == "doc created" and rows[0]["placed_what"] == "kit CTS log"


def test_file_mtime_is_the_weak_fallback(tmp_path):
    bins(tmp_path, "A", source="no stamp here")
    os.utime(tmp_path / "A.json", (D1104, D1104))
    cache = {"placed_bins": {"A": {"ts": D1126, "kit": "k"}}}
    rows, s = A.census(plan("A"), str(tmp_path / "p.json"), str(tmp_path), cache=cache, kit_sinks={})
    assert rows[0]["verdict"] == "STALE" and rows[0]["basis"] == "file mtime" and s["weak_mtime_basis"] == 1


def test_no_placed_record_and_no_bins_are_not_checked(tmp_path):
    bins(tmp_path, "A", source="wave 11-04")
    p = plan("A", "B")
    p["partition_types"]["C"] = {"outline_um": [1, 1], "clock": {"tap_mode": "density"}}
    p["partitions"].append({"name": "pc", "type": "C"})
    rows, s = A.census(p, str(tmp_path / "p.json"), str(tmp_path), cache={}, kit_sinks={})
    v = {r["type"]: r for r in rows}
    assert v["A"]["verdict"] == v["B"]["verdict"] == v["C"]["verdict"] == "NOT-CHECKED"
    assert v["B"]["why"] == "sink bins file not found" and v["C"]["why"] == "density type without sink bins"
    assert s["not_checked"] == 3 and s["stale"] == 0


def test_never_raises():
    assert A.findings(None, "p")[0].startswith("WARN ADV-SINKBIN-AGE not checked")


def test_pre_keywords_do_not_break_the_check():
    """ADV-SINKBIN-AGE PRE crash 11-27 (rt 7fb0b8cad197): plan_advisory.run passes asbuilt= / baseline= / bind_out= to every
    advisory; census() refused them with a TypeError, so PRE read the check as not checked on every gate.  A plan with no bins,
    one with bins in an old format, and one with an unreadable bins file all yield WARN lines only, never a raise."""
    import json as _json
    import tempfile as _tf
    from pathlib import Path as _P
    import adv_sinkbin_age as SBA
    import plan_advisory as PA
    d = _P(_tf.mkdtemp(prefix="sba-kw-"))
    (d / "old_bins.json").write_text(_json.dumps([[1, 2, 3]]))           # old format: a bare list, no dict / no stamps
    (d / "bad_bins.json").write_text("{not json")
    plans = [
        {"partitions": [{"type": "a"}], "partition_types": {"a": {"clock": {"tap_mode": "density"}}}},
        {"partitions": [{"type": "a"}], "partition_types": {"a": {"clock": {"tap_mode": "density", "sink_bins_file": "old_bins.json"}}}},
        {"partitions": [{"type": "a"}], "partition_types": {"a": {"clock": {"tap_mode": "density", "sink_bins_file": "bad_bins.json"}}}},
        {"partition_types": {"a": "not-a-dict"}},
    ]
    for raw in plans:
        pp = str(d / "plan.json")
        out = SBA.findings(raw, pp, tree=str(d), asbuilt="/x/asbuilt.json", baseline="/x/base.json", bind_out="/x/bind")
        assert out and all(x.startswith("WARN ADV-SINKBIN-AGE") for x in out), out
        assert not any("TypeError" in x for x in out), out
        lines = PA.run(raw, pp, str(d), checks=["SINKBIN-AGE"], jobs=1, asbuilt="/x/asbuilt.json", baseline="/x/base.json")
        assert not any("not checked" in x and "TypeError" in x for x in lines), lines
