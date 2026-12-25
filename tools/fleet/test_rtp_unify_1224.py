"""UNIFY 12-24 (COORD): the repo counter carries what the hub copy 7a851f4f179c had and the repo lacked: strap report-only (OWNER 12-03), the known_defect field
of a DO_NOT_COUNT hit, the masked-timing rule (COORD 12-03), the abutment/tile credit (OWNER 12-07 provisional), the cache lock (REVIEW-R26), and a report of
every counted type that leaves the count (COUNT-DROP).  Tile tests: test_tile_*.py beside this file."""
import json, os, sys, pathlib
import pytest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import release_tree_plan as R  # noqa: E402
import count_signoff as CS  # noqa: E402


@pytest.fixture(autouse=True)
def _host_independent(tmp_path, monkeypatch):
    """no test reads this host's archive listing, signed store, home or hub state (the archive gate is loaded by path inside load(), so it is steered by environment)"""
    for k, v in (("FLEET_VIZ_STATE", tmp_path / "state"), ("OT_SIGNED_STORE", tmp_path / "store"), ("HOME", tmp_path / "home")):
        monkeypatch.setenv(k, str(v))
    monkeypatch.delenv("AGIDOCK_ARCHIVE_INDEX", raising=False)
    monkeypatch.setattr(R, "COUNT_DROP_ACK", tmp_path / "no-ack.tsv")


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


def new_cache(signed=("a",), recs=None, retired=None, scanned=None):
    return dict(generated=2.0, plans=dict(p=plan(signed)), errors=[], scanned=["host"] if scanned is None else scanned,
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


def test_an_ack_row_must_have_exactly_five_columns_and_a_ruling(tmp_path):
    f = tmp_path / "a.tsv"
    f.write_text("p\tsigned_types\tfour\t2026-12-25\n"                       # 4 columns: no ruling named
                 "p\tsigned_types\tempty\t2026-12-25\t\n"                   # 5 columns, ruling empty
                 "p\tsigned_types\tsix\t2026-12-25\truling\textra\n"       # 6 columns
                 "p\tsigned_types\tok\t2026-12-25\truling\n")
    assert R.drop_acks(f) == {("p", "signed_types", "ok")}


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


# ---- timing_masked: boundaries, exception filter, the reasons branch (PR-REVIEW-4) -------------------------------------------------------
def lint_rec(errors, un="PASS", reasons=()):
    return dict(verdict="SIGNED", checks=dict(unconstrained=dict(verdict=un), sdc_lint=dict(verdict="FAIL", errors=errors)), reasons=list(reasons))


@pytest.mark.parametrize("period,counts", [("832.5", True), ("833.0", True), ("833.5", True), ("832.4", False), ("833.6", False), ("832.49", False), ("833.51", False)])
def test_the_833_ps_period_window_has_exact_edges(period, counts):
    assert CS.counts_signed(lint_rec(["units/relaxation: clock clk period %s x 1 ps" % period])) is counts


@pytest.mark.parametrize("cmd", ["set_false_path", "set_multicycle_path", "set_max_delay", "set_min_delay", "set_disable_timing", "set_clock_groups", "set_case_analysis"])
def test_a_parse_or_unknown_finding_that_names_an_exception_command_masks_timing(cmd):
    assert CS.counts_signed(lint_rec(["parse (fail-closed): line 4"])) is True
    assert CS.counts_signed(lint_rec(["parse (fail-closed): line 4: %s -from a -to b" % cmd])) is False
    assert CS.counts_signed(lint_rec(["forbidden / unknown command: %s" % cmd])) is False
    assert CS.counts_signed(lint_rec(["forbidden / unknown command: set_foo"])) is True


def test_a_period_finding_outside_the_form_masks_timing():
    assert CS.counts_signed(lint_rec(["units/relaxation: clock clk period 833 x 2 ps"])) is False


def test_sdc_lint_named_in_the_reasons_masks_timing_even_when_its_own_verdict_is_not_fail():
    r = dict(verdict="SIGNED", checks=dict(unconstrained=dict(verdict="PASS"), sdc_lint=dict(verdict="PASS")), reasons=["sdc_lint: clock removed"])
    assert CS.counts_signed(r) is False
    r["reasons"] = ["sdc_lint: NOT RUN (no sdc)"]                                  # a check that did not run is not a finding
    assert CS.counts_signed(r) is True
    r["reasons"] = []
    assert CS.counts_signed(r) is True


# ---- _drop_keys: a type's record is found under the module its plan maps it to; a design under its module -------------------------------
def test_a_type_whose_record_is_named_by_its_plan_module_is_found_when_it_drops():
    old = dict(generated=1.0, plans=dict(p=dict(plan(("t",)), plan_types={"t": "mod"})), signed_records=[rec_of("mod", "/r/m/signoff.json")])
    new = dict(generated=2.0, plans=dict(p=plan(())), signed_records=[], retired_records=[])
    _, fatal = R.review_drops(old, new, acks=set(), today="2026-12-24")
    assert len(fatal) == 1 and "database missing" in fatal[0] and "/r/m/signoff.json" in fatal[0]


def test_a_design_with_a_variant_suffix_is_found_under_its_module():
    old = dict(generated=1.0, plans=dict(p=plan(designs=("mod#v1",))), signed_records=[rec_of("mod", "/r/m/signoff.json")])
    new = dict(generated=2.0, plans=dict(p=plan(())), signed_records=[], retired_records=[])
    _, fatal = R.review_drops(old, new, acks=set(), today="2026-12-24")
    assert len(fatal) == 1 and "signed_designs mod#v1" in fatal[0]


# ---- load(): previous state ungated, aborted refresh, older scan ---------------------------------------------------------------------------
def steer(monkeypatch, tmp_path, old, refreshed):
    cache = tmp_path / "c.json"
    cache.write_text(json.dumps(old))
    monkeypatch.setattr(R, "CACHE", cache)
    monkeypatch.setattr(R, "carry_unreachable", lambda n, o: n)
    monkeypatch.setattr(R, "merge_with_cache", lambda n, o: n)
    monkeypatch.setattr(R, "exclude_known_defect_units", lambda n: n)
    monkeypatch.setattr(R, "refresh", refreshed)
    return cache


def test_a_unit_that_was_only_pending_archive_and_vanished_is_a_drop(tmp_path, monkeypatch):
    old = old_cache()
    old["plans"]["p"]["pending_archive_types"] = {"x": ["host:/r/x/signoff.json"]}       # the cache on disk is gated: x is not in signed_types
    old["signed_records"].append(rec_of("x", "/r/x/signoff.json"))
    steer(monkeypatch, tmp_path, old, lambda *a, **k: new_cache(signed=("a", "b", "c"), recs=[rec_of(n, "/r/%s/signoff.json" % n) for n in "bc"], retired=[dict(rec_of("x", "/r/x/signoff.json"), retired="gone")]))
    got, err = R.load(force=True)
    assert "x" in got["count_under_review"]["p"]["signed_types"]


def test_a_unit_that_is_pending_archive_now_is_credited_not_a_drop(tmp_path, monkeypatch):
    old = old_cache()
    def fresh(*a, **k):
        n = new_cache(signed=("a", "b"), recs=[rec_of(n, "/r/%s/signoff.json" % n) for n in "bc"])
        n["plans"]["p"]["pending_archive_types"] = {"c": ["host:/r/c/signoff.json"]}       # credited, waiting for the archive
        return n
    steer(monkeypatch, tmp_path, old, fresh)
    got, err = R.load(force=True)
    assert not (got.get("count_under_review") or {}).get("p")


def test_an_aborted_refresh_keeps_the_old_cache_and_publishes_nothing(tmp_path, monkeypatch):
    old = old_cache()
    def boom(*a, **k):
        raise R.CountRefreshAborted("COUNT-ABORT: tree incomplete")
    cache = steer(monkeypatch, tmp_path, old, boom)
    got, err = R.load(force=True)
    assert got == old and err == "COUNT-ABORT: tree incomplete"
    assert json.loads(cache.read_text()) == old


def test_a_refresh_that_fails_otherwise_says_so_and_keeps_the_old_cache(tmp_path, monkeypatch):
    def boom(*a, **k):
        raise RuntimeError("disk")
    steer(monkeypatch, tmp_path, old_cache(), boom)
    got, err = R.load(force=True)
    assert got["generated"] == 1.0 and err.startswith("plan layer refresh failed (disk)")


def test_when_the_guard_skips_the_cache_write_load_returns_the_kept_number(tmp_path, monkeypatch):
    kept = dict(generated=5.0, plans=dict(p=plan(("k1", "k2"))), errors=[], marker="newer")
    cache = steer(monkeypatch, tmp_path, kept, lambda *a, **k: dict(generated=3.0, plans=dict(p=plan(("k1", "k2", "k3"))), errors=[], marker="older"))
    monkeypatch.setattr(R, "REFRESH_S", 0)
    got, err = R.load(force=True)
    assert got["marker"] == "newer" and sorted(got["plans"]["p"]["signed_types"]) == ["k1", "k2"]      # the number agrees with the cache on disk
    assert json.loads(cache.read_text())["marker"] == "newer" and "not published" in err


def test_a_record_of_a_host_that_was_not_scanned_is_not_gone_it_stays_under_review():
    new, fatal = R.review_drops(old_cache(), new_cache(retired=HELD[1:], scanned=["origin/main"]), acks=set(), today="2026-12-24")      # b: no record, host not read
    assert fatal == []
    u = new["count_under_review"]["p"]["signed_types"]["b"]
    assert "not scanned" in u["reason"] and "b" in new["plans"]["p"]["signed_types"]


def test_a_record_of_a_scanned_host_that_is_missing_is_still_fatal():
    new, fatal = R.review_drops(old_cache(), new_cache(retired=HELD[1:], scanned=["host"]), acks=set(), today="2026-12-24")
    assert len(fatal) == 1 and "database missing" in fatal[0]


def test_equal_generated_stamps_publish_the_new_scan(tmp_path, monkeypatch):
    """REVIEW-R26 guard is `have <= new`: the SAME stamp is not older, so the fresh scan replaces the cache (a `<` would keep the stale one forever)."""
    kept = dict(generated=5.0, plans=dict(p=plan(("k1",))), errors=[], marker="old")
    cache = steer(monkeypatch, tmp_path, kept, lambda *a, **k: dict(generated=5.0, plans=dict(p=plan(("k1", "k2"))), errors=[], marker="new"))
    monkeypatch.setattr(R, "REFRESH_S", 0)
    got, err = R.load(force=True)
    assert got["marker"] == "new", err
    assert json.loads(cache.read_text())["marker"] == "new"


def test_a_record_found_in_the_new_set_is_checked_even_when_its_host_was_not_scanned():
    """the host list says 'not read', yet the record is in the new set (e.g. the git/signed-store copy): the database-sha guard must still judge it, not wave it through as 'unseen'."""
    changed = [dict(name="b", top="b", scan_host="host", path="/r/b/signoff.json", odb_sha="b" * 64)]
    new, fatal = R.review_drops(old_cache(), new_cache(recs=changed, retired=HELD[1:], scanned=["origin/main"]), acks=set(), today="2026-12-24")
    assert len(fatal) == 1 and "another database sha" in fatal[0] and "no publish" in fatal[0]


# ---- COUNT-MOVED-TO-ARCHIVE (COUNT-AUDIT 12-24): a record whose host path is gone but whose record + database are archived on AGIdock is not 'gone' ----------
RID, ODB = "c" * 64, "d" * 64
IHEAD = "die\telement\tkind\trecord\tdb\trtx_db\tsize\tsha256\tpack\tmeta\tstatus\tsrc"


def irow(rid=RID, odb=ODB, status="RTX-FULL-AGI-META", el="b"):
    return "\t".join(["s81", el, "t", rid, "/x/6_final.odb", "", "1", odb, "", "/archive/s81/b__ax_dddddddddd/signoff.json", status, "AUTO-EXPORT"])


def moved_world(tmp_path, monkeypatch, rows, bsha=ODB, bid=RID):
    """a cache whose counted b has a store_id + odb sha and whose scan no longer finds it; the INDEX file next to the cache"""
    cache = tmp_path / "c.json"
    monkeypatch.setattr(R, "CACHE", cache)
    monkeypatch.setattr(R, "COUNT_DROP_ACK", tmp_path / "none.tsv")
    if rows is not None:
        (tmp_path / "agidock_archive_index.json").write_text(json.dumps(dict(agidock_index_tsv="\n".join([IHEAD] + rows))))
    old = old_cache()
    for r in old["signed_records"]:
        if r["name"] == "b": r.update(odb_sha=bsha, store_id=bid)
    cache.write_text(json.dumps(old))
    monkeypatch.setattr(R, "carry_unreachable", lambda n, o: n)
    monkeypatch.setattr(R, "merge_with_cache", lambda n, o: n)
    monkeypatch.setattr(R, "exclude_known_defect_units", lambda n: n)
    monkeypatch.setattr(R, "refresh", lambda *a, **k: new_cache(retired=HELD[1:]))      # b: host path gone, not retired
    return cache


def test_a_record_moved_to_the_archive_publishes_and_stays_counted(tmp_path, monkeypatch):
    cache = moved_world(tmp_path, monkeypatch, [irow()])
    got, err = R.load(force=True)
    assert "no publish" not in (err or "")
    assert "b" in got["plans"]["p"]["signed_types"] and "UNDER-REVIEW" in got["plans"]["p"]["signed_types"]["b"][0]       # still in the number
    line = "COUNT-MOVED-TO-ARCHIVE b record %s odb %s row /x/6_final.odb" % (RID[:8], ODB[:8])
    assert line in got["errors"] and json.loads(cache.read_text())["count_moved_to_archive"] == [line]
    assert "archived on AGIdock" in got["plans"]["p"]["signed_types"]["b"][0]


@pytest.mark.parametrize("rows", [None, [], [irow(odb="e" * 64)], [irow(status="PENDING")], [irow(rid="e" * 64)], [irow(status="ARCHIVED-STREAM NO-DB")],
                                  [irow(odb=ODB[:12])], [irow(rid=RID[:8])], [irow(el="b").replace("RTX-FULL-AGI-META", "")]])
def test_without_a_matching_archived_row_a_gone_record_stays_fatal(tmp_path, monkeypatch, rows):
    cache = moved_world(tmp_path, monkeypatch, rows)
    before = cache.read_text()
    got, err = R.load(force=True)
    assert "COUNT-DROP p signed_types b" in err and "database missing" in err and "no publish" in err
    assert cache.read_text() == before


def test_a_record_without_its_full_shas_cannot_be_proven_moved(tmp_path, monkeypatch):
    moved_world(tmp_path, monkeypatch, [irow()], bsha=ODB[:12], bid=RID[:12])                  # the old record holds only 12 hex: unequal strings
    got, err = R.load(force=True)
    assert "database missing" in err


def test_archived_stream_row_with_both_full_shas_counts_as_moved():
    old, new = old_cache(), new_cache(retired=HELD[1:])
    for r in old["signed_records"]:
        if r["name"] == "b": r.update(odb_sha=ODB, store_id=RID)
    _, fatal = R.review_drops(old, new, acks=set(), today="2026-12-24", index_rows=[dict(record=RID, sha256=ODB, status="ARCHIVED-STREAM", db="/archive/x", meta="/archive/m")])
    assert fatal == []


def test_short_or_missing_shas_never_prove_a_move():
    new = new_cache(retired=HELD[1:])
    for odb, rid, row in [("d" * 8, "c" * 8, dict(record="c" * 8, sha256="d" * 8)),        # equal but shorter than 12 hex
                          (None, None, dict(record="", sha256="")),                         # nothing on either side
                          ("d" * 64, None, dict(record="", sha256="d" * 64))]:              # the record id missing on both sides
        old = old_cache()
        for r in old["signed_records"]:
            if r["name"] == "b": r.update(odb_sha=odb, store_id=rid)
        _, fatal = R.review_drops(old, new_cache(retired=HELD[1:]), acks=set(), today="2026-12-24", index_rows=[dict(row, status="RTX-FULL-AGI-META")])
        assert len(fatal) == 1 and "database missing" in fatal[0]


def full(**kw):
    return dict(dict(record=RID, sha256=ODB, status="RTX-FULL-AGI-META", db="", rtx_db="/rtx/6_final.odb", meta="/archive/m/signoff.json", src="AUTO-EXPORT"), **kw)


BREC = dict(name="b", top="b", scan_host="host", path="/r/b/signoff.json", odb_sha=ODB, store_id=RID)


@pytest.mark.parametrize("ok", [full(), full(status="ARCHIVED-BOTH", db="/a/x", rtx_db=""), full(status="ARCHIVED-STREAM", db="/a/x")])
def test_rows_the_archive_gate_accepts_prove_a_move(ok):
    assert R.moved_to_archive(BREC, [full(record="e" * 64), ok]) is ok


@pytest.mark.parametrize("bad", [full(rtx_db=""), full(meta=""), full(status="ARCHIVED-BOTH-PARTIAL", db="/a/x"), full(status="RTX-FULL-AGI-META NO-DB"), full(status="ARCHIVED-STREAM"),
                                 full(status="ARCHIVED-STREAM", db="/a/x", meta=""), full(status="DELETED-SUPERSEDED"), full(status="SHA-DIFFERS"), full(status=""),
                                 full(src="AUTO-EXPORT TIER-ROUTED[x]"), full(src="DRC-NOT-RUN"), full(sha256=ODB[:63]), full(record=RID[:12])])
def test_an_incomplete_or_control_row_never_proves_a_move(bad):
    assert R.moved_to_archive(BREC, [bad]) is None
    assert R.moved_to_archive(dict(BREC, odb_sha=ODB[:12], store_id=RID[:12]), [dict(full(), sha256=ODB[:12], record=RID[:12])]) is None


def run(tmp_path):
    got, err = R.load(force=True)
    b = ((got["count_under_review"] if "count_under_review" in got else {}).get("p", {}).get("signed_types", {})).get("b")
    return got, err or "", b


def test_the_proof_travels_through_later_runs_and_is_asked_again_each_time(tmp_path, monkeypatch):
    cache = moved_world(tmp_path, monkeypatch, [irow()])
    for n in range(3):
        got, err, b = run(tmp_path)
        assert "no publish" not in err and "COUNT-MOVED-TO-ARCHIVE b" in b["reason"], n
        assert [r["store_id"] for r in b["moved_records"]] == [RID] and "b" in got["plans"]["p"]["signed_types"]
        assert not any(r["name"] == "b" for r in got["signed_records"])                # the later runs live on the carried record alone
        assert len(got["count_moved_to_archive"]) == 1
    before = cache.read_text()
    (tmp_path / "agidock_archive_index.json").write_text(json.dumps(dict(agidock_index_tsv="\n".join([IHEAD, irow(status="ARCHIVED-BOTH-PARTIAL")]))))
    got, err, _ = run(tmp_path)
    assert "COUNT-DROP p signed_types b" in err and "no publish" in err and cache.read_text() == before


def test_a_moved_record_is_checked_again_even_when_its_old_host_is_not_scanned(tmp_path, monkeypatch):
    moved_world(tmp_path, monkeypatch, [irow()])
    run(tmp_path)
    monkeypatch.setattr(R, "refresh", lambda *a, **k: new_cache(retired=HELD[1:], scanned=["other"]))
    assert "COUNT-MOVED-TO-ARCHIVE" in run(tmp_path)[2]["reason"]
    (tmp_path / "agidock_archive_index.json").unlink()
    assert "database missing" in run(tmp_path)[1]


def test_an_ack_row_or_a_new_record_ends_the_carried_proof(tmp_path, monkeypatch):
    moved_world(tmp_path, monkeypatch, [irow()])
    run(tmp_path)
    again = new_cache(signed=("a", "b"), recs=[rec_of("b", "/new/b/signoff.json")], retired=HELD[1:])
    monkeypatch.setattr(R, "refresh", lambda *a, **k: again)
    got, err, b = run(tmp_path)
    assert b is None and got["plans"]["p"]["signed_types"]["b"] == ["host:/r/b/signoff.json"] and got["count_moved_to_archive"] == []


@pytest.mark.parametrize("fn,rows,why", [
    ("dnc_rows", [dict(host="x", dir="/none/", state="HOLD", reason="KNOWN-DEFECT[C-X] short", date="d", ids=None, rec_ids=set(), odb_ids={ODB})], "DO_NOT_COUNT"),
    ("revoked_rows", [dict(die="s81", name="b", key="odb:" + ODB, reason="measured fail", date="d")], "COUNT-REVOKED"),
    ("revoked_rows", [dict(die="s81", name="b", key="sha256:" + "9" * 64, reason="measured fail", date="d")], "cannot be excluded"),
    ("retired_refs", {"host:/r/b/signoff.json": "replaced"}, "replaced")])
def test_a_hold_on_a_moved_record_is_named_not_hidden_by_the_move(tmp_path, monkeypatch, fn, rows, why):
    moved_world(tmp_path, monkeypatch, [irow()])
    monkeypatch.setattr(R, fn, lambda *a: rows)
    for _ in range(2):
        _, err, b = run(tmp_path)
        assert "no publish" not in err and why in b["reason"] and "COUNT-MOVED-TO-ARCHIVE" in b["reason"]


def test_a_netlist_revocation_uses_the_field_of_the_record(monkeypatch):
    monkeypatch.setattr(R, "revoked_rows", lambda *a: [dict(die="s81", name="b", key="sha256:" + "9" * 64, reason="m", date="d")])
    monkeypatch.setattr(R, "split_ported_holds", lambda recs, coord=None: (recs, []))
    monkeypatch.setattr(R, "SIGNED_SOURCE", "scan")
    monkeypatch.setattr(R, "sh_ssh", lambda *a, **k: pytest.fail("asked the host of a record that left it"))
    assert R.moved_hold(dict(BREC, netlist_sha="8" * 64)) is None
    assert "COUNT-REVOKED" in R.moved_hold(dict(BREC, netlist_sha="9" * 64))


def test_a_ported_hold_on_a_moved_record_is_named(monkeypatch):
    seen = []
    monkeypatch.setattr(R, "split_ported_holds", lambda recs, coord=None: (seen.extend(recs), ([], [dict(recs[0], retired="MERGED-DRC-PENDING")]))[1])
    assert R.moved_hold(BREC) == "MERGED-DRC-PENDING" and seen == [BREC]
