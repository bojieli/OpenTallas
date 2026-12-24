"""UNIFY 12-24 (COORD): the repo counter carries what the hub copy 7a851f4f179c had and the repo lacked: strap report-only (OWNER 12-03), the known_defect field
of a DO_NOT_COUNT hit, the masked-timing rule (COORD 12-03), the abutment/tile credit (OWNER 12-07 provisional), the cache lock (REVIEW-R26), and a report of
every counted type that leaves the count (COUNT-DROP).  Tile tests: test_tile_*.py beside this file."""
import json, os, sys, pathlib
import pytest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import release_tree_plan as R  # noqa: E402
import count_signoff as CS  # noqa: E402


def rec(**ch):
    return dict(verdict="SIGNED", checks=ch, reasons=[])


# ---- masked timing (hub counts_signed first line) -------------------------------------------------------------------------------------
def test_unconstrained_endpoints_do_not_count():
    assert CS.counts_signed(rec(unconstrained=dict(verdict="FAIL"))) is False
    assert CS.counts_signed(dict(rec(), reasons=["unconstrained: 3 endpoints"])) is False


def test_a_clean_record_still_counts():
    assert CS.counts_signed(rec(unconstrained=dict(verdict="PASS"))) is True


def test_sdc_lint_parse_only_with_a_passing_unconstrained_check_is_report_only():
    ok = rec(unconstrained=dict(verdict="PASS"), sdc_lint=dict(verdict="FAIL", errors=["parse (fail-closed): line 4"]))
    assert CS.counts_signed(ok) is True


def test_sdc_lint_real_finding_or_no_unconstrained_proof_does_not_count():
    bad = rec(unconstrained=dict(verdict="PASS"), sdc_lint=dict(verdict="FAIL", errors=["clock period 900 ps removes the check"]))
    assert CS.counts_signed(bad) is False
    noproof = rec(sdc_lint=dict(verdict="FAIL", errors=["parse (fail-closed): line 4"]))
    assert CS.counts_signed(noproof) is False


def test_the_remote_scan_text_carries_the_masked_timing_rule():
    ns = {}
    exec(compile(CS.REMOTE_PY, "remote", "exec"), ns)
    assert ns["counts_signed"](rec(unconstrained=dict(verdict="FAIL"))) is False
    assert ns["counts_signed"](rec(unconstrained=dict(verdict="PASS"))) is True


# ---- DO_NOT_COUNT keeps the defect visible --------------------------------------------------------------------------------------------
def test_a_dnc_hit_keeps_the_known_defect_class_as_a_record_field():
    r = dict(name="u1", top="u1", generated="2026-12-01", scan_host="epyc7", path="/x/y/signoff.json", store_id="a" * 64)
    row = dict(host="epyc7", dir="/x/y/", state="HOLD", reason="KNOWN-DEFECT[C-ROUTE-DRC-REAL] real short", date="d", rec_ids=set(), odb_ids=set())
    kept, gone = R.split_dnc([r], [row])
    assert kept == [] and gone[0]["known_defect"] == "C-ROUTE-DRC-REAL" and gone[0]["retired"].startswith("DO_NOT_COUNT")
    row2 = dict(row, reason="plain marker without a class")
    kept, gone = R.split_dnc([r], [row2])
    assert "known_defect" not in gone[0]


# ---- COUNT-DROP: a counted type never leaves unreported ---------------------------------------------------------------------------------
def plan(signed=(), composed=()):
    return dict(signed_types={t: ["r"] for t in signed}, abutment_credited={t: ["tile"] for t in composed})


def test_count_drops_lists_what_left_the_count_per_plan():
    old = dict(plans=dict(p=plan(("a", "b", "c")), q=plan(("x",))))
    new = dict(plans=dict(p=plan(("a",)), q=plan(("x", "y"))))
    assert R.count_drops(old, new) == {"p": ["b", "c"]}


def test_a_type_that_moved_to_the_provisional_tile_credit_is_not_a_drop():
    old = dict(plans=dict(p=plan(("a", "col"))))
    new = dict(plans=dict(p=plan(("a",), composed=("col",))))
    assert R.count_drops(old, new) == {}


def test_nothing_to_compare_nothing_reported():
    assert R.count_drops(None, dict(plans={})) == {}
    assert R.count_drops(dict(plans=dict(p=plan(("a",)))), dict(plans={})) == {}


def test_load_reports_the_drop_in_errors_and_the_cache(tmp_path, monkeypatch):
    cache = tmp_path / "c.json"
    old = dict(generated=1.0, plans=dict(p=plan(("a", "b"))), errors=[])
    cache.write_text(json.dumps(old))
    monkeypatch.setattr(R, "CACHE", cache)
    new = dict(generated=2.0, plans=dict(p=plan(("a",))), errors=[])
    monkeypatch.setattr(R, "refresh", lambda *a, **k: new)
    monkeypatch.setattr(R, "carry_unreachable", lambda n, o: n)
    monkeypatch.setattr(R, "merge_with_cache", lambda n, o: n)
    monkeypatch.setattr(R, "exclude_known_defect_units", lambda n: n)
    got, err = R.load(force=True)
    assert got["count_dropped"] == {"p": ["b"]}
    assert any(e.startswith("COUNT-DROP p: 1 type(s)") and "b" in e for e in got["errors"])
    assert json.loads(cache.read_text())["count_dropped"] == {"p": ["b"]}


def test_an_older_scan_never_replaces_a_newer_cache(tmp_path, monkeypatch):
    cache = tmp_path / "c.json"
    cache.write_text(json.dumps(dict(generated=5.0, plans={}, marker="newer")))
    monkeypatch.setattr(R, "CACHE", cache)
    monkeypatch.setattr(R, "REFRESH_S", 0)
    monkeypatch.setattr(R, "refresh", lambda *a, **k: dict(generated=3.0, plans={}, errors=[], marker="older"))
    monkeypatch.setattr(R, "carry_unreachable", lambda n, o: n)
    monkeypatch.setattr(R, "merge_with_cache", lambda n, o: n)
    monkeypatch.setattr(R, "exclude_known_defect_units", lambda n: n)
    R.load(force=True)
    assert json.loads(cache.read_text())["marker"] == "newer"
    monkeypatch.setattr(R, "refresh", lambda *a, **k: dict(generated=9.0, plans={}, errors=[], marker="newest"))
    R.load(force=True)
    assert json.loads(cache.read_text())["marker"] == "newest"


# ---- the coordination directory is required ------------------------------------------------------------------------------------------
def test_a_coord_dir_without_lanes_stops_the_counter_loudly(tmp_path, monkeypatch):
    monkeypatch.setattr(R, "COORD_DIR", tmp_path)
    with pytest.raises(SystemExit) as e:
        R.require_lanes()
    assert "OT_COORD_DIR" in str(e.value) and "no lanes/" in str(e.value)
    (tmp_path / "lanes").mkdir()
    R.require_lanes()


def test_refresh_calls_require_lanes_before_it_reads_anything(tmp_path, monkeypatch):
    monkeypatch.setattr(R, "COORD_DIR", tmp_path)
    called = []
    monkeypatch.setattr(R, "sweep_stale_tmp", lambda: called.append("swept") or [])
    with pytest.raises(SystemExit):
        R.refresh()
    assert called == []


# ---- provisional tile credit is never carried as signed -----------------------------------------------------------------------------------
def test_a_composed_type_is_never_carried_forward_as_signed(monkeypatch):
    monkeypatch.setattr(R, "revoked_rows", lambda *a, **k: [])
    old = dict(generated=1.0, plans=dict(p=dict(die="s81", signed_types=dict(col=["epyc7:/a/signoff.json"], flat=["epyc7:/b/signoff.json"]),
                                              abutment_credited=dict(col=["tile"]))))
    new = dict(unreachable_hosts=["epyc7"], plans=dict(p=dict(die="s81", signed_types={}, plan_types=dict(col="col", flat="flat"))))
    out = R.carry_unreachable(new, old, retired=set(), names={})
    assert sorted(out["plans"]["p"]["signed_types"]) == ["flat"]


# ---- refresh wires the abutment credit (source guard: the full refresh needs a repo + hosts) ---------------------------------------------
def test_refresh_computes_the_abutment_credit_on_a_copy_of_signed_types():
    src = open(R.__file__).read()
    body = src[src.index("def refresh("):src.index("def merge_with_cache")]
    assert "abutment_credit(ent['die'], dict(st), tm, composition_doc(ent['die']), tile_recs, names)" in body
    assert "ent['abutment_credited']" in body and "tile_recs = recs +" in body
