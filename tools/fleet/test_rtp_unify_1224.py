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


# ---- COUNT-DROP: a counted unit never leaves the count unreported; it stays UNDER REVIEW until COORD's acknowledgement row ------------------
def plan(signed=(), composed=(), designs=()):
    return dict(signed_types={t: ["host:/r/%s/signoff.json" % t] for t in signed}, abutment_credited={t: ["tile"] for t in composed},
                signed_designs={t: ["host:/d/%s/signoff.json" % t] for t in designs}, plan_types={t: t for t in signed})


def rec_of(name, path, odb="a" * 64):
    return dict(name=name, top=name, scan_host="host", path=path, odb_sha=odb)


def old_cache(**kw):
    return dict(generated=1.0, plans=dict(p=plan(("a", "b", "c"))), errors=[],
                signed_records=[rec_of(n, "/r/%s/signoff.json" % n) for n in "abc"], **kw)


def new_cache(signed=("a",), recs=None, retired=None):
    return dict(generated=2.0, plans=dict(p=plan(signed)), errors=[],
                signed_records=[rec_of("a", "/r/a/signoff.json")] + (recs or []), retired_records=retired or [])


def test_count_drops_lists_what_left_the_count_per_plan():
    old = dict(plans=dict(p=plan(("a", "b", "c")), q=plan(("x",))))
    new = dict(plans=dict(p=plan(("a",)), q=plan(("x", "y"))))
    assert R.count_drops(old, new) == {"p": {"signed_types": ["b", "c"]}}


def test_designs_are_watched_too():
    old = dict(plans=dict(p=plan(designs=("d1", "d2"))))
    new = dict(plans=dict(p=plan(designs=("d1",))))
    assert R.count_drops(old, new) == {"p": {"signed_designs": ["d2"]}}


def test_a_type_that_moved_to_the_provisional_tile_credit_is_not_a_drop():
    old = dict(plans=dict(p=plan(("a", "col"))))
    new = dict(plans=dict(p=plan(("a",), composed=("col",))))
    assert R.count_drops(old, new) == {}


def test_nothing_to_compare_nothing_reported():
    assert R.count_drops(None, dict(plans={})) == {}
    assert R.count_drops(dict(plans=dict(p=plan(("a",)))), dict(plans={})) == {}


HELD = [dict(name="b", top="b", scan_host="host", path="/r/b/signoff.json", odb_sha="a" * 64, retired="DO_NOT_COUNT host:/r/b/ d: merged DRC row names another core"),
        dict(name="c", top="c", scan_host="host", path="/r/c/signoff.json", odb_sha="a" * 64, retired="MERGED-DRC-PENDING")]


def test_a_drop_without_an_ack_row_stays_in_the_number_under_review_with_date_and_reason():
    new, fatal = R.review_drops(old_cache(), new_cache(retired=HELD), acks=set(), today="2026-12-24")
    assert fatal == []
    st = new["plans"]["p"]["signed_types"]
    assert sorted(st) == ["a", "b", "c"]                                           # still published
    assert all(R.UNDER_REVIEW + " since 2026-12-24" in st[k][0] for k in "bc") and R.UNDER_REVIEW not in st["a"][0]
    u = new["count_under_review"]["p"]["signed_types"]
    assert u["b"]["since"] == "2026-12-24" and "another core" in u["b"]["reason"] and u["c"]["reason"] == "MERGED-DRC-PENDING"


def test_the_first_seen_date_is_kept_on_the_next_run():
    new, _ = R.review_drops(old_cache(), new_cache(retired=HELD), acks=set(), today="2026-12-24")
    again = new_cache(retired=HELD)
    again2, fatal = R.review_drops(dict(new, signed_records=old_cache()["signed_records"]), again, acks=set(), today="2026-12-27")
    assert fatal == [] and again2["count_under_review"]["p"]["signed_types"]["b"]["since"] == "2026-12-24"
    ref = again2["plans"]["p"]["signed_types"]["b"][0]
    assert ref.count(R.UNDER_REVIEW) == 1                                          # the tag never stacks


def test_a_drop_with_an_ack_row_leaves_the_count():
    acks = {("p", "signed_types", "b")}
    new, fatal = R.review_drops(old_cache(), new_cache(retired=HELD), acks=acks, today="2026-12-24")
    assert fatal == [] and sorted(new["plans"]["p"]["signed_types"]) == ["a", "c"]
    assert new["count_drop_acked"] == [dict(plan="p", kind="signed_types", name="b")]
    assert sorted(new["count_under_review"]["p"]["signed_types"]) == ["c"]


def test_a_changed_database_sha_is_an_error_not_a_publish():
    changed = [dict(name="b", top="b", scan_host="host", path="/r/b/signoff.json", odb_sha="b" * 64)]
    new, fatal = R.review_drops(old_cache(), new_cache(recs=changed, retired=HELD[1:]), acks=set(), today="2026-12-24")
    assert len(fatal) == 1 and "another database sha" in fatal[0] and "no publish" in fatal[0]


def test_a_missing_record_is_an_error_not_a_publish():
    new, fatal = R.review_drops(old_cache(), new_cache(retired=HELD[1:]), acks=set(), today="2026-12-24")      # b is neither signed nor retired: gone
    assert len(fatal) == 1 and "database missing" in fatal[0] and fatal[0].startswith("COUNT-DROP p signed_types b")


def test_an_ack_row_file_is_read_with_all_five_fields(tmp_path):
    f = tmp_path / "a.tsv"
    f.write_text("# head\np\tsigned_types\tb\t2026-12-25\tCOORD told the user\np\tsigned_types\tc\t\tno date\nonly\tthree\tfields\n")
    assert R.drop_acks(f) == {("p", "signed_types", "b")}


def test_load_publishes_under_review_and_stops_on_a_fatal_drop(tmp_path, monkeypatch):
    cache = tmp_path / "c.json"
    monkeypatch.setattr(R, "CACHE", cache)
    monkeypatch.setattr(R, "COUNT_DROP_ACK", tmp_path / "none.tsv")
    old = old_cache()
    cache.write_text(json.dumps(old))
    monkeypatch.setattr(R, "carry_unreachable", lambda n, o: n)
    monkeypatch.setattr(R, "merge_with_cache", lambda n, o: n)
    monkeypatch.setattr(R, "exclude_known_defect_units", lambda n: n)
    monkeypatch.setattr(R, "refresh", lambda *a, **k: new_cache(retired=HELD))
    got, err = R.load(force=True)
    assert sorted(got["plans"]["p"]["signed_types"]) == ["a", "b", "c"] and any(e.startswith("COUNT-DROP p: 2 signed_types under review") for e in got["errors"])
    assert json.loads(cache.read_text())["count_under_review"]["p"]["signed_types"]["b"]["since"]
    cache.write_text(json.dumps(old))
    monkeypatch.setattr(R, "refresh", lambda *a, **k: new_cache(recs=[dict(name="b", top="b", scan_host="host", path="/r/b/signoff.json", odb_sha="b" * 64)]))
    got, err = R.load(force=True)
    assert got["generated"] == 1.0 and "no publish" in err                          # the old cache stays, nothing is written
    assert json.loads(cache.read_text())["generated"] == 1.0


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
