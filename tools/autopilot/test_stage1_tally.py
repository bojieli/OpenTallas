"""stage1_tally + nested tiers + record bodies that survive the archive drain (S1-TALLY 12-06)."""
import base64
import gzip
import hashlib
import json

import pytest
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import routed_tier as T
import stage1_tally as S
import hub_coord

CACHE = {"plans": {"p": {"die": "qwen_kvsys", "plan_types": {"a": None, "b": None, "c": None, "d": "mod_d"}, "signed_types": {"a": [], "c": []},
                         "abutment_credited": {"c": ["tile"]}, "designs": {"core_x": {"module": "core_x"}}, "signed_designs": {}}}}


def seed_required_ledgers(coord):
    """PUBLISH-PATH-TRUTH 12-16: a publish refuses when a required count ledger is missing (a missing
    hold or exclude list is not an empty one).  A test that publishes therefore has to stand up the
    ledgers a real hub carries -- that is the contract, not fixture noise."""
    lanes = Path(coord) / "lanes"
    lanes.mkdir(parents=True, exist_ok=True)
    for name in hub_coord.REQUIRED_LEDGERS:
        if not (lanes / name).exists():
            (lanes / name).parent.mkdir(parents=True, exist_ok=True)
            (lanes / name).write_text("# seeded by the test: %s\n" % name)
    return lanes

def item(el, src="", routed=True, **kw):
    return dict(dict(die="qwen_kvsys", element=el, source="INDEX", routed_evidence=routed, record="r" + el, src=src), **kw)


def by_unit(rows):
    return {r["unit"]: r for r in rows}


def test_basis_private_outline_and_remaining():
    rows = by_unit(S.tally([item("mod_d", src="x:/ECTLK/q3__302.4x172.8/signoff.json"), item("core_x", src="x:/autopilot/closed/core_x"),
                            item("b", routed=False)], CACHE,
                           {("KV", "b"): {"stage": "grt", "cause_class": "DRC"}}, {("KV", "b"): {"owner_lane": "KV-PLAN", "class": "K1"}}))
    assert (rows["a"]["stage1"], rows["a"]["basis"]) == ("yes", S.SIGNOFF)
    assert rows["c"]["basis"] == S.COMPOSED                                  # OWNER 12-07: provisional, neither stage 1 nor signed
    assert (rows["c"]["stage1"], rows["c"]["signed"]) == ("no", "no") and rows["c"]["blocker"].startswith("PROVISIONAL")
    assert (rows["d"]["basis"], rows["d"]["outline"]) == (S.EVIDENCE, "PRIVATE-OUTLINE")
    assert (rows["core_x"]["basis"], rows["core_x"]["outline"]) == (S.EVIDENCE, "")
    assert (rows["b"]["stage1"], rows["b"]["stage"], rows["b"]["blocker"], rows["b"]["owner"]) == ("no", "grt", "K1", "KV-DISPATCH")
    t = S.summary(rows.values())["KV"]
    assert (t["units"], t["stage1"], t["unsigned_stage1"], t["private"], t["remaining"]) == (5, 3, 2, 1, 2)
    assert "Non-HBM units without stage 1: 2" in S.replication_text(list(rows.values()), "s")


def test_write_makes_the_three_tables(tmp_path):
    seed_required_ledgers(tmp_path)
    cache = tmp_path / "c.json"
    cache.write_text(json.dumps(CACHE))
    S.write([], cache, tmp_path, "now")
    for name in ("STAGE1-TALLY.tsv", "STAGE1-SUMMARY.txt", "REPLICATION.tsv"):
        assert (tmp_path / "lanes" / name).read_text()


def _rt_and_patched(tmp_path, rt_files, patched_files):
    """build a fake rt/current/tools/autopilot (rt_files: name -> content) and a fake tools-patched/x/tools/autopilot
    (patched_files: name -> content); return (rt_current_dir, patched_autopilot_dir)"""
    rt = tmp_path / "rt" / "current" / "tools" / "autopilot"
    rt.mkdir(parents=True)
    for n, c in rt_files.items():
        (rt / n).write_text(c)
    patched = tmp_path / "coord" / "tools-patched" / "x" / "tools" / "autopilot"
    patched.mkdir(parents=True)
    for n, c in patched_files.items():
        (patched / n).write_text(c)
    return rt.parent.parent, patched


def test_patched_copy_drift_flags_a_divergent_patched_copy(tmp_path, monkeypatch):
    # COUNT-CHANGES flap (12-15): a patched hub-local copy pinned past the point rt/current picked up a real fix.
    rt, patched = _rt_and_patched(tmp_path, {"routed_tier.py": "FIXED", "stage1_tally.py": "B", "tally_marks.py": "C"},
                                   {"routed_tier.py": "STALE-PRE-FIX", "stage1_tally.py": "B", "tally_marks.py": "C"})
    monkeypatch.setenv(S.RT_CURRENT_ENV, str(rt))
    drift = S._patched_copy_drift(patched)
    assert "PATCHED COPY DRIFT" in drift and "routed_tier.py" in drift
    assert "stage1_tally.py" not in drift and "tally_marks.py" not in drift     # only the file that actually differs is named


def test_patched_copy_drift_silent_when_the_patched_copy_matches_rt_current(tmp_path, monkeypatch):
    rt, patched = _rt_and_patched(tmp_path, {"routed_tier.py": "SAME"}, {"routed_tier.py": "SAME"})
    monkeypatch.setenv(S.RT_CURRENT_ENV, str(rt))
    assert S._patched_copy_drift(patched) == ""


def test_patched_copy_drift_never_checked_for_a_plain_release_copy(tmp_path, monkeypatch):
    # not a "tools-patched" path at all -> no check, even though rt/current (if it existed) would disagree
    release = tmp_path / "rt" / "f3b8f859596b" / "tools" / "autopilot"
    release.mkdir(parents=True)
    (release / "routed_tier.py").write_text("whatever")
    monkeypatch.setenv(S.RT_CURRENT_ENV, str(tmp_path / "does-not-exist"))
    assert S._patched_copy_drift(release) == ""


def test_patched_copy_drift_silent_when_rt_current_is_unreachable(tmp_path, monkeypatch):
    # a dev/test sandbox has no /srv/opentallas-scratch2 mount at all: that is normal, not drift
    patched = tmp_path / "coord" / "tools-patched" / "x" / "tools" / "autopilot"
    patched.mkdir(parents=True)
    (patched / "routed_tier.py").write_text("A")
    monkeypatch.setenv(S.RT_CURRENT_ENV, str(tmp_path / "rt" / "current"))      # never created
    assert S._patched_copy_drift(patched) == ""


def test_patched_copy_drift_flags_a_file_missing_from_rt_current(tmp_path, monkeypatch):
    # a file renamed or removed upstream is drift too -- not "nothing to compare" (code-review R1 on PR #13)
    rt, patched = _rt_and_patched(tmp_path, {"stage1_tally.py": "B"}, {"routed_tier.py": "A", "stage1_tally.py": "B"})
    monkeypatch.setenv(S.RT_CURRENT_ENV, str(rt))
    drift = S._patched_copy_drift(patched)
    assert "routed_tier.py" in drift and "stage1_tally.py" not in drift


def test_a_patched_copy_without_grt_layer_table_is_flagged_loudly(tmp_path, monkeypatch):
    """#196 follow-up: tally_marks imports grt_layer_table; a patched copy that lacks it would mark nothing, silently"""
    assert "grt_layer_table.py" in S.PATCHED_TOOL_FILES
    rt, patched = _rt_and_patched(tmp_path, {"routed_tier.py": "A", "grt_layer_table.py": "G"}, {"routed_tier.py": "A"})
    monkeypatch.setenv(S.RT_CURRENT_ENV, str(rt))
    drift = S._patched_copy_drift(patched)
    assert "PATCHED COPY DRIFT" in drift and "grt_layer_table.py" in drift and "routed_tier.py" not in drift


def test_patched_copy_drift_flags_everything_when_rt_currents_autopilot_dir_is_gone(tmp_path, monkeypatch):
    # rt/current itself resolves, but its tools/autopilot layout moved or was removed entirely
    rt_current = tmp_path / "rt" / "current"
    rt_current.mkdir(parents=True)
    patched = tmp_path / "coord" / "tools-patched" / "x" / "tools" / "autopilot"
    patched.mkdir(parents=True)
    (patched / "routed_tier.py").write_text("A")
    monkeypatch.setenv(S.RT_CURRENT_ENV, str(rt_current))
    assert "routed_tier.py" in S._patched_copy_drift(patched)


def test_tools_line_names_the_drift(tmp_path, monkeypatch):
    rt, patched = _rt_and_patched(tmp_path, {"routed_tier.py": "FIXED"}, {"routed_tier.py": "STALE"})
    monkeypatch.setenv(S.RT_CURRENT_ENV, str(rt))
    line = S._tools_line(patched)
    assert line.startswith("patched hub-local copy x;") and "PATCHED COPY DRIFT: routed_tier.py" in line


def test_tools_line_uses_a_precomputed_drift_without_recomputing_it(tmp_path, monkeypatch):
    # code-review R2 on PR #13: _write_locked computes drift once and must thread it through, not re-read/re-compare
    # the patched copy's files against rt/current a second time every run
    patched = tmp_path / "coord" / "tools-patched" / "x" / "tools" / "autopilot"
    patched.mkdir(parents=True)
    (patched / "routed_tier.py").write_text("whatever")
    monkeypatch.setenv(S.RT_CURRENT_ENV, str(tmp_path / "does-not-exist"))      # a real recompute would yield ""
    line = S._tools_line(patched, drift="FAKE DRIFT TEXT FROM THE CALLER")
    assert "FAKE DRIFT TEXT FROM THE CALLER" in line


def test_write_logs_patched_copy_drift_to_its_own_tsv_and_the_published_header(tmp_path, monkeypatch):
    seed_required_ledgers(tmp_path)
    cache = tmp_path / "c.json"
    cache.write_text(json.dumps(CACHE))
    rt, patched = _rt_and_patched(tmp_path, {"routed_tier.py": "FIXED"}, {"routed_tier.py": "STALE"})
    monkeypatch.setenv(S.RT_CURRENT_ENV, str(rt))
    monkeypatch.setattr(S, "_here", lambda: patched)
    S.write([], cache, tmp_path, "now")
    drift_tsv = (tmp_path / "lanes" / "PATCHED-COPY-DRIFT.tsv").read_text()
    assert "PATCHED COPY DRIFT: routed_tier.py" in drift_tsv
    assert "PATCHED COPY DRIFT" in (tmp_path / "lanes" / "PUBLISHED-COUNT.txt").read_text()


def test_write_leaves_no_drift_tsv_when_the_patched_copy_matches_rt_current(tmp_path, monkeypatch):
    seed_required_ledgers(tmp_path)
    cache = tmp_path / "c.json"
    cache.write_text(json.dumps(CACHE))
    rt, patched = _rt_and_patched(tmp_path, {"routed_tier.py": "SAME"}, {"routed_tier.py": "SAME"})
    monkeypatch.setenv(S.RT_CURRENT_ENV, str(rt))
    monkeypatch.setattr(S, "_here", lambda: patched)
    S.write([], cache, tmp_path, "now")
    assert not (tmp_path / "lanes" / "PATCHED-COPY-DRIFT.tsv").exists()
    assert "PATCHED COPY DRIFT" not in (tmp_path / "lanes" / "PUBLISHED-COUNT.txt").read_text()


def res(signed, routed, drc, timing, reason=""):
    return dict(die="s81", signed_off=signed, routed=routed, routed_drc=drc, routed_timing=timing, reason=reason, tier="x")


def test_tiers_are_nested_and_conflicts_leave_every_tier():
    items = [T.nest(res(True, False, False, False, "signed off by the counter; not ROUTED: no sign-off record")),
             T.nest(res(True, True, True, True)),
             T.nest(res(True, False, False, False, "signed off by the counter; not ROUTED: macros not powered (UNPOWERED)")),
             T.nest(res(False, True, False, False))]
    v = T.per_die(items)["s81"]
    assert v["signed_off"] <= v["routed_drc"] <= v["routed"] and v["signed_off"] <= v["routed_timing"]
    assert (v["signed_off"], v["routed"], v["routed_by_signoff"], v["signed_conflict"]) == (2, 3, 1, 1)
    assert items[0]["routed_evidence"] is False and items[0]["tier_basis"] == "SIGNOFF"


def test_record_body_stays_after_the_listing_drops_it(tmp_path):
    raw = json.dumps({"verdict": "SIGNED"}).encode()
    rid = hashlib.sha256(raw).hexdigest()
    blob = base64.b64encode(gzip.compress(raw)).decode()
    listing = {"agidock_record_blobs": {rid: blob, "0" * 64: blob}}
    assert list(T.record_bodies(listing, tmp_path)) == [rid]      # the wrong id is refused
    assert T.record_bodies({}, tmp_path)[rid]["verdict"] == "SIGNED"
    rows = [{"meta": "m", "record": rid}, {"meta": "shared", "record": rid}, {"meta": "shared", "record": "f" * 64}]
    assert list(T.with_bodies({}, rows, T.record_bodies({}, tmp_path))["agidock_count_signoffs"]) == ["m"]


def test_an_older_view_of_a_record_is_not_a_conflict():
    bad = "signed off by the counter; not ROUTED: record database sha aa != exported database bb"
    twin = [dict(res(True, True, True, True), source="INDEX", record="r"), dict(res(True, False, False, False, bad), source="INDEX", record="r")]
    lone = dict(res(True, False, False, False, bad), source="INDEX", record="q")
    items = T.superseded_views([T.nest(c) for c in twin + [lone]])
    v = T.per_die(items)["s81"]
    assert (v["signed_off"], v["signed_conflict"], items[1]["tier_basis"]) == (1, 1, "SUPERSEDED-VIEW")


def test_a_unit_with_only_held_records_leaves_stage1(monkeypatch):                    # COORD 12-08
    import stage1_tally as S
    monkeypatch.setattr(S, "plan_units", lambda cache: {S.DIES[0][0]: {"u": dict(names=["u"], signed=False, composed=False, unmatched=False, kind="type")}})
    item = dict(die=S.DIES[0][0], element="u", record="a" * 64, odb_sha256="b" * 64, routed=True, routed_evidence=True, source="INDEX")
    assert S.tally([item], {})[0]["stage1"] == "yes"
    row = S.tally([item], {}, held=(frozenset(), frozenset({"b" * 12})))[0]
    assert row["stage1"] == "no" and row["outline"] == "CITES-HELD-RECORD"


def test_blank_hash_rows_retire_nothing_and_unproven_repairs_are_refused(tmp_path):    # REVIEW-R26
    import routed_tier as T
    import merged_drc_gate as MG
    (tmp_path / "DB-OUTLINE.tsv").write_text("\t1\t1\tblank sha\n1442.88\t1226.88\tshifted row\n")
    assert T.load_outlines(tmp_path)[1] == {}
    assert MG.key_ids("db:/") == (set(), set()) and not MG.id_match("", {""}) and not MG.id_match(None, {""})
    for src, db, proven, routed in (("h:/x/COL-CREDIT/cfg7/roll/u/signoff.json", "a" * 64, set(), False),
                                    ("h:/x/COL-CREDIT/cfg7/roll/u/signoff.json", "a" * 64, {"a" * 64}, True),
                                    ("h:/x/other/u/signoff.json", "a" * 64, set(), True)):
        res = dict(src=src, odb_sha256=db, routed=True, signed_off=False)
        T.drop_unproven_repair(res, {}, proven)
        assert res["routed"] is True                          # OWNER 12-09 Option A: counted, marked
        assert bool(res.get("repair_unproven")) is (not routed)


def test_one_published_count_and_an_older_scan_writes_nothing(tmp_path):              # REVIEW-R26
    import json
    import stage1_tally as S
    seed_required_ledgers(tmp_path)
    (tmp_path / "lanes" / ".tally.scan").write_text("200")
    txt = S.published_text([dict(die="QC", stage1="yes", signed="no")], "t", "r1", {"records": "ab"}, "s")
    assert "SIGNED OFF (sign-off counter): 0 " in txt and "ROUTED, stage 1 (NOT a sign-off number): 1 " in txt and "run r1" in txt


def test_writer_uses_exact_count_alias_and_preserves_hold_precedence(tmp_path):
    lanes = tmp_path / "lanes"
    seed_required_ledgers(lanes.parent)
    cache = tmp_path / "cache.json"
    cache.write_text(json.dumps(CACHE))
    (lanes / "COUNT-ALIAS.tsv").write_text("qwen_kvsys\tblock_b_top\tb\tarchived under its top\n")
    older = item("b", record="a" * 64, odb_sha256="1" * 64, routed_drc_evidence=True)
    repaired = item("block_b_top", record="e" * 64, odb_sha256="2" * 64, routed_drc_evidence=True)
    unrelated = item("block_b_top_extra", record="0" * 64, routed_drc_evidence=True, routed_timing_evidence=True)
    wrong_die = item("block_b_top", die="s81", record="0" * 64, routed_drc_evidence=True, routed_timing_evidence=True)
    inputs = [older, repaired, unrelated, wrong_die]
    S.write(inputs, cache, tmp_path, "now")
    tally = lanes / "STAGE1-TALLY.tsv"
    assert S.previous_tally(tally)["KV", "b"]["record"] == older["record"]
    (lanes / "COUNT-DO-NOT-COUNT.tsv").write_text(
        "db:" + older["odb_sha256"] + "\tHOLD\tKNOWN-DEFECT[C-SUPERSEDED-EXPORT] replaced ODB " + older["odb_sha256"] + "\n"
    )
    S.write(inputs, cache, tmp_path, "now")
    repaired_row = S.previous_tally(tally)["KV", "b"]
    assert (repaired_row["basis"], repaired_row["record"], repaired_row["odb_sha256"]) == (
        S.EVIDENCE, repaired["record"], repaired["odb_sha256"]
    )
    assert repaired["element"] == "block_b_top"


def test_an_alias_named_record_is_judged_against_its_units_slot(tmp_path):            # REVIEW-R27 re-review of 281e8a5859
    import routed_tier as T
    (tmp_path / "SLOT-OUTLINES.tsv").write_text("S81\tleaf\t10\t10\tp\n")
    res = dict(die="s81", element="s81p_leaf", odb_sha256="a" * 64, routed=True, signed_off=False)
    T.drop_wrong_outline(res, {}, T.load_outlines(tmp_path), {("s81", "s81p_leaf"): "leaf"})
    assert res["routed"] is False and "outline" in res["reason"]


def test_change_baseline_survives_a_restored_tally(tmp_path):                         # REVIEW-R27
    lanes = tmp_path / "lanes"
    seed_required_ledgers(lanes.parent)
    cache = tmp_path / "cache.json"
    cache.write_text(json.dumps(CACHE))
    S.write([item("b", record="a" * 64, odb_sha256="1" * 64)], cache, tmp_path, "t1")
    old = (lanes / "STAGE1-TALLY.tsv").read_text()
    S.write([], cache, tmp_path, "t2")
    n = (lanes / "COUNT-CHANGES.tsv").read_text().count("\n")
    (lanes / "STAGE1-TALLY.tsv").write_text(old)                                      # what the hub sync did
    S.write([], cache, tmp_path, "t3")
    assert (lanes / "COUNT-CHANGES.tsv").read_text().count("\n") == n


def test_the_same_scan_republishes_after_an_input_change(tmp_path):                   # 12-09: %f rounding blocked it
    lanes = tmp_path / "lanes"
    seed_required_ledgers(lanes.parent)
    cache = tmp_path / "cache.json"
    cache.write_text(json.dumps(dict(CACHE, generated=1796803503.7095377)))
    S.write([item("b", record="a" * 64, odb_sha256="1" * 64)], cache, tmp_path, "t1")
    first = (lanes / "PUBLISHED-COUNT.txt").read_text()
    S.write([item("b", record="a" * 64, odb_sha256="1" * 64)], cache, tmp_path, "t2")
    assert (lanes / "PUBLISHED-COUNT.txt").read_text() != first


def test_the_published_count_has_one_headline_without_hbm():                          # R30 12-09
    import stage1_tally as S
    rows = [dict(die="QC", stage1="yes", signed="yes", equivalence="EQUIVALENT"), dict(die="HBM", stage1="yes", signed="yes"), dict(die="KV", stage1="yes", signed="no", equivalence="EQUIVALENT")]
    txt = S.published_text(rows, "t", "r", {}, "s")
    assert txt.splitlines()[2] == "HEADLINE (use this one): HEAD+QC sign-off, timing + DRC proven: 0 of 1 counted units (HEAD 0 of 0, QC 0 of 1); signed as counted 1 / routed 2 (viewable not computed; clean routed, no mark: 2; block-pin short scan done: not computed) across the four dies; of the signed: DRC proven 0 / unknown 1 / fail 0; routed under the current gate (no die-pad-hit label) 2 of 2; signed units with no database 0; HBM parked, separate, not in the headline: signed 1"


def test_held_note_splits_real_shorts_from_the_cfg7_clock_open(tmp_path):          # COORD 12-09
    (tmp_path / "COUNT-DO-NOT-COUNT.tsv").write_text(
        "db:a/\tHOLD\tKNOWN-DEFECT[C-ROUTE-DRC-REAL]: PIN-SHORT: QC/x: ODB\\nrow\\n".replace("\\n", "\n")
        + "db:b/\tHOLD\tKNOWN-DEFECT[C-ROUTE-DRC-REAL]: PIN-SHORT: qwen_kvsys y: ODB\n"
        + "db:c/\tHOLD\tKNOWN-DEFECT[C-ROUTE-DRC-REAL]: CFG7-CLOCK-OPEN: S81/col_z: ODB\n")
    t = S.held_note(tmp_path)
    assert "real pin-to-pin shorts (not stage 1, not signed off): 2 databases (KV 1, QC 1)" in t
    assert "CFG7-CLOCK-OPEN (not stage 1, not signed off): 1 databases (S81 1)" in t


def test_clean_counts_and_no_readback_mark():                                    # COORD 12-09
    import tally_marks as M
    rows = [dict(die="S81", stage1="yes", signed="yes", equivalence="EQUIVALENT"),
            dict(die="S81", stage1="yes", signed="no", equivalence="EQUIVALENT", no_readback="x"),
            dict(die="QC", stage1="yes", signed="yes", equivalence="NOT-EQUIVALENT"),
            dict(die="KV", stage1="no", signed="no")]
    assert M.clean_counts(rows) == (1, 3, 1, 2)


def test_route_drc_from_a_bound_receipt_of_this_database():                       # COORD 12-09
    import record_meta as RM
    sha = "b" * 64
    rec = dict(route=dict(drc=0, binding=dict(state="BOUND-RECEIPT", odb_sha256=sha)))
    ev = RM.tier_evidence(rec)
    assert ev["drc_router"] == 0 and ev["drc_router_source"] == "route.binding BOUND-RECEIPT odb " + sha


def test_withdrawn_deck_rows_are_marked_not_pass(tmp_path):                       # COORD 12-09 MDRC-CORES withdrawal
    import tally_marks as M
    a, b = "a" * 64, "b" * 64
    (tmp_path / "COLUMN-DECK.tsv").write_text("%s\tPASS\tx\n%s\tOPEN\ty\n" % (a, b))
    (tmp_path / "COLUMN-DECK-WITHDRAWN.tsv").write_text("%s\twrong core build\n%s\twrong core build\n" % (a, b))
    d = M.column_deck(tmp_path)
    assert d[a] == "WITHDRAWN" and d[b] == "OPEN"          # a PASS becomes WITHDRAWN; an OPEN hold is untouched


def test_gate_label_and_no_valid_deck_counts():                                   # COORD R36 P2/P5
    import tally_marks as M
    rows = [dict(die="S81", unit="col_a", stage1="yes", signed="no", mdrc_recheck="merged deck not run", gate_check=""),
            dict(die="S81", unit="col_b", stage1="yes", signed="no", mdrc_recheck="landing/deck result withdrawn: x", gate_check=""),
            dict(die="QC", unit="u", stage1="yes", signed="yes", mdrc_recheck="", gate_check="unverifiable"),
            dict(die="QC", unit="v", stage1="yes", signed="yes", mdrc_recheck="", gate_check="")]
    assert M.no_valid_deck_count(rows) == 2
    n, tot, per = M.gate_unverifiable(rows)
    assert (n, tot, dict(per)) == (1, 2, {"QC": 1})


def test_a_hold_never_holds_the_record_that_replaces_it():                         # COORD R36 / Codex 12-10: dsdv_eng_rr_h0
    import merged_drc_gate as MG
    old, new = "a" * 12, "b" * 12
    recs, odbs = MG.hold_ids("KNOWN-DEFECT[C-CHILD-CORE-SHORT]: S81/x record %s lacks the stage; replaced by record %s" % (old, new))
    assert recs == {old} and not odbs
    assert MG.hold_ids("KNOWN-DEFECT[C-CHILD-CORE-SHORT]: S81/x superseded by record %s" % new) == (set(), set())


def test_alternative_signed_totals_are_marks_only():                                 # COORD R36 (Codex)
    import tally_marks as M
    rows = [dict(die="QC", stage1="yes", signed="yes", die_obligation="signed: counter source unverified (x; alternative witness: no (0 stored))"),
            dict(die="QC", stage1="yes", signed="yes", die_obligation="signed: counter source unverified (x; alternative witness: yes: store record a)"),
            dict(die="S81", stage1="yes", signed="yes", die_obligation=""), dict(die="KV", stage1="yes", signed="no", die_obligation="")]
    assert M.alt_signed(rows) == (3, 2, 2, 1, 1, 0)


def test_open_pin_marks_match_columns_by_last_segment(tmp_path):                      # COORD R36 MDRC-CORES
    import tally_marks as M
    (tmp_path / "MDRC-COLUMN-OPENPINS.tsv").write_text("unit\tfamily\topens_total\topens_cfg7_seq\topens_other\nclabc\tF2\t10\t9\t1\npv1\tF1\t3\t2\t1\n")
    assert M.open_pin_table(tmp_path) == {"clabc": 9, "pv1": 2}
    rows = [dict(stage1="yes", die="S81", unit="col_x__t1__clabc", open_pins="m"), dict(stage1="yes", die="S81", unit="col_y", open_pins="")]
    assert M.open_pins_count(rows) == (1, 2)


def test_pinned_landing_open_rows_are_provisional_marks_not_holds(tmp_path):        # COORD R36 12-10, provisional until reconciled
    import routed_tier as T
    a, b, c, d = "a" * 64, "b" * 64, "c" * 64, "d" * 64
    (tmp_path / "COLUMN-DECK.tsv").write_text(
        "%s\tOPEN\tMDRC-CORES 12-09 FULL-PINNED landing only (pv11111111, family F1; x)\n"
        "%s\tOPEN\tMDRC-CORES 12-09 landing only (pv22222222; view-matched core builds)\n"
        "%s\tFAIL\tMDRC-CORES 12-09 FULL-PINNED landing only (pv33333333)\n"
        "%s\tOPEN\tMDRC-CORES 12-09 full merged deck (pv387d6579, original db)\n" % (a, b, c, d))
    assert T.column_deck_failed(tmp_path) == {b, c, d}
    (tmp_path / "COLUMN-DECK-WITHDRAWN.tsv").write_text(
        f"{b}\twrong core build\n{c}\twrong landing core build\n{d}\twrong landing core build\n")
    assert T.column_deck_failed(tmp_path) == {c, d}


def test_marks_to_clear_rows_exclude_pending_and_rank_head_qc_first():                # OWNER 12-10
    import tally_marks as M
    rows = [dict(die="KV", unit="k", stage1="yes", signed="yes", equivalence="PENDING", router_drc="router DRC 3", owner="o1"),
            dict(die="HEAD", unit="h", stage1="yes", signed="no", equivalence="PENDING", layout_replace="x", owner="-"),
            dict(die="QC", unit="q", stage1="yes", signed="yes", equivalence="NOT-EQUIVALENT", owner="o3"),
            dict(die="S81", unit="p", stage1="yes", signed="no", equivalence="PENDING", owner="o4")]
    text, summ, cnt = M.marks_to_clear(rows)
    lines = text.strip().split("\n")[1:]
    assert [l.split("\t")[0] for l in lines] == ["HEAD", "QC", "KV"] and "PENDING" not in text
    assert [line.split("\t")[4] for line in lines] == ["HEAD-FIX", "o3", "o1"]
    assert cnt[("HEAD", "layout-to-replace")] == 1 and cnt[("QC", "not-equivalent")] == 1 and cnt[("KV", "router-DRC>0")] == 1
    assert M.clean_pending_marked(rows)[0] == 0 and M.clean_counts(rows)[0] == 1


def test_slot_not_checked_is_its_own_class_and_not_a_mark():                           # COORD 12-10
    import tally_marks as M
    rows = [dict(die="S81", unit="a", stage1="yes", signed="no", equivalence="PENDING", slot_unchecked="NOT-CHECKED: x"),
            dict(die="S81", unit="b", stage1="yes", signed="no", equivalence="PENDING")]
    assert M.clean_counts(rows)[0] == 2 and M.clean_counts_slot_strict(rows)[0] == 1 and M.slot_unchecked_count(rows) == 1
    assert [c for c, _ in M.mark_classes(rows[0])] == ["slot-not-checked"]


def test_pin_moved_is_its_own_class_in_marks_to_clear():                               # DIE-S81-KV 12-10
    import tally_marks as M
    r = dict(die="S81", unit="u", stage1="yes", signed="no", equivalence="PENDING", slot_fit="PIN-MOVED: signal pins off the plan")
    assert [c for c, _ in M.mark_classes(r)] == ["pin-moved"]


def test_mdrc_text_is_classified_once_not_split_on_semicolons():                         # COORD R37 C4
    import tally_marks as M
    r = dict(die="S81", unit="col_x", stage1="yes", signed="no", equivalence="PENDING",
             mdrc_recheck="PRL table not loaded in the route; routed+DRC and replication credit not valid; merged deck not run")
    assert sorted(c for c, _ in M.mark_classes(r)) == ["PRL", "merged-deck-not-run"]


def test_series_is_kept_in_time_order(tmp_path):                                      # COORD R37 C1
    import stage1_tally as S
    f = tmp_path / "STAGE1-SERIES.tsv"
    f.write_text("# h\n2026-12-09 22:10\t1\n2026-12-09 22:05\t2\n2026-12-09 22:05\t2\n")
    S.sort_series(f)
    assert f.read_text().split("\n")[1:3] == ["2026-12-09 22:05\t2", "2026-12-09 22:10\t1"]


def test_archive_pending_is_a_label_not_a_mark():                                       # COORD R37 C7
    import tally_marks as M, routed_tier as T
    assert "ARCHIVE-PENDING" in T.EXPORT_STATUS
    r = dict(die="QC", unit="u", stage1="yes", signed="no", equivalence="PENDING", archive_pending="ARCHIVE-PENDING: x")
    assert [c for c, _ in M.mark_classes(r)] == ["archive-pending"] and not M.is_marked(r)


def test_signoff_basis_with_a_verified_database_becomes_evidence(tmp_path):              # COORD 12-10
    import tally_marks as M
    sha = "a" * 64
    (tmp_path / "SIGNED-VERIFIED.tsv").write_text("# h\nQC\tu\t%s\tyes\t0\tPASS\tblk\tn\nQC\tv\t%s\tyes\t3\tPASS\tblk\tn\n" % (sha, "b" * 64))
    assert M.evidence_checked(tmp_path) == {sha}


def test_marks_progress_keeps_the_first_count_as_baseline():                            # COORD R39
    import tally_marks as M
    from collections import Counter
    first = M.marks_progress("", Counter({("S81", "PRL"): 40, ("QC", "PRL"): 6}), "t1")
    assert "PRL\t46\tt1\t46\t0" in first
    later = M.marks_progress(first, Counter({("S81", "PRL"): 30}), "t2")
    assert "PRL\t46\tt1\t30\t16" in later


def test_router_drc_read_table(tmp_path):                                              # COORD 12-10: marks get fixed
    import tally_marks as M
    sha = "c" * 64
    (tmp_path / "ROUTER-DRC-READ.tsv").write_text("# h\nQC\tu\t%s\t0\tarchived signoff.json\nQC\tv\t%s\t3\tx\n" % (sha, "d" * 64))
    assert M.router_drc_read(tmp_path) == {sha: (0.0, "archived signoff.json"), "d" * 64: (3.0, "x")}


def test_summary_counts_one_selected_set():
    rows = [dict(die="S81", unit="a", stage1="yes", basis=S.EVIDENCE, signed="yes", outline=""),
            dict(die="S81", unit="b", stage1="no", basis=S.EVIDENCE, signed="no", outline=""),     # a routed record dropped later by a gate: remaining, not evidence
            dict(die="S81", unit="c", stage1="no", basis="", signed="no", outline="")]
    t = S.summary(rows)["S81"]
    assert (t["stage1"], t[S.EVIDENCE], t["remaining"]) == (1, 1, 2) and t["units"] == 3


def test_daily_signed_splits_new_runs_from_lifts(tmp_path):
    (tmp_path / "COUNT-CHANGES.tsv").write_text(
        "# h\n2026-12-10 19:10 run x\tHEAD\ta\tstage1 yes signed no\tstage1 yes signed yes\tnew record / database 1\n"
        "2026-12-10 19:41 run y\tQC\tb\tstage1 yes signed no\tstage1 yes signed yes\thold or exclusion lifted on database 2\n")
    assert "2026-12-10\t1\t1\t0" in S.daily_signed(tmp_path)


def test_published_text_unscanned_by_die_r50_21():
    """R50-21: the headline names the unscanned counted units per die next to the scan-done number"""
    import stage1_tally as t
    rows = [dict(die="S81", unit="u", stage1="yes", signed="no", basis=t.EVIDENCE, odb_sha256="a" * 64, record="r", outline="", archive_pending="",
                 die_obligation="", layout_replace="", slot_fit="", die_keepout="", old_stack="", param_default="", router_drc="", no_readback="", equivalence="")]
    txt = t.published_text(rows, "s", "r1", {}, "x", (0, 1), None, "1 (S81 1, HEAD 0, QC 0, KV 0)")
    assert "block-pin short scan done: 0 of 1, unscanned 1 (S81 1, HEAD 0, QC 0, KV 0)" in txt


def test_publish_inputs_carry_marks_and_holds_r50_20():
    import stage1_tally as t
    assert "DIE-OBLIGATION.tsv" in t.PUBLISH_INPUTS and "EXPORT-HOLD.tsv" in t.PUBLISH_INPUTS


def test_attach_signed_records_note_r52():
    """R52 12-12: signed_record_note says WHY, instead of a silent blank, when the independent counter list disagrees or has no entry"""
    import stage1_tally as t
    rows = [
        dict(signed="yes", odb_sha256="a" * 64, record="r1"),               # no independent entry at all
        dict(signed="yes", odb_sha256="b" * 64, record="r2"),               # independent entry names a DIFFERENT record
        dict(signed="yes", odb_sha256="c" * 64, record="same"),             # independent entry agrees
        dict(signed="no", odb_sha256="d" * 64, record="r4"),                # not signed: both columns stay blank
    ]
    cache = {"signed_records": [{"store_id": "other", "odb_sha": "b" * 64}, {"store_id": "same", "odb_sha": "c" * 64}]}
    t.attach_signed_records(rows, cache, "/nonexistent")
    assert rows[0]["signed_record"] == "" and "no independent" in rows[0]["signed_record_note"]
    assert rows[1]["signed_record"] == "other" and "different record" in rows[1]["signed_record_note"]
    assert rows[2]["signed_record"] == "same" and rows[2]["signed_record_note"] == ""
    assert rows[3]["signed_record"] == "" and rows[3]["signed_record_note"] == ""


def _exported(reason):
    return dict(plan="current", source="INDEX", record="a" * 64, odb_sha256="b" * 64, reason=reason)


def test_export_only_still_refuses_the_12_08_pin_pair_and_pc_clock_gates():
    """owner 12-10's export_only() names exactly six label-only categories (scan, PG, hash-bound evidence, outline, die-bay, router-DRC);
    drop_unswept and drop_pc_unchecked (routed_tier.py, COORD 12-08) are NOT among them and must stay real blockers, not labels."""
    held = (frozenset(), frozenset())
    assert S.export_only(_exported("no pin-pair scan of this database"), held) is False
    assert S.export_only(_exported("KV PC database without a passing pcc / pcf clock pin check (lanes/PCCLK-CHECK.tsv)"), held) is False


def test_export_only_still_grants_the_six_owner_1210_label_categories():
    held = (frozenset(), frozenset())
    for reason in (
        "all-layer short scan NOT RUN",                                                               # scan
        "short scan was of another database (abc123456789)",                                          # scan
        "macros not powered (UNPOWERED)",                                                              # PG
        "macro unit recorded without the pin-metal check result (sign-off tools older than 12-08 14:35Z): record again",  # PG
        "hashless record (record id / database sha256 not 64 hex)",                                   # hash-bound evidence
        "record database sha abc123456789 != exported database def987654321",                         # hash-bound evidence
        "outline of this database not read",                                                           # outline
        "new record without a passing stage-1 die-bay read-back (lanes/DIEBAY-GATE.tsv, DIEBAY-READBACK.tsv)",  # die-bay
        "router DRC count from 5_2_route.json not recorded",                                           # router-DRC
    ):
        assert S.export_only(_exported(reason), held) is True, reason


def test_export_only_still_refuses_holds_and_shorts_and_child_macros():
    held = (frozenset(), frozenset())
    assert S.export_only(_exported("known short (sidecar scan 1); held, not deleted"), held) is False
    assert S.export_only(_exported("HOLD row on this export's directory (defect of the route, power or netlist); held, not deleted"), held) is False
    assert S.export_only(_exported("record is of a child landing macro (foo), not of this type"), held) is False


def _pending(reason="router DRC count from 5_2_route.json not recorded", **kw):
    """the real early window (COUNT-CHANGES flap, 12-15): routed=False with one of EXPORT_ONLY_OK's own allowed soft
    labels, because this record's OWN evidence (router DRC / short scan / power) has not landed yet -- but it is
    already hash-bound (record id + database sha both 64-hex and consistent; routed_tier._routed_reason sets
    hash_bound True at that point, well before any of those later, softer checks even run)."""
    return dict(dict(plan="current", source="INDEX", die="qwen_kvsys", record="a" * 64, odb_sha256="b" * 64,
                      hash_bound=True, routed=False, routed_evidence=False, signed_off=False, reason=reason), **kw)


def test_the_blind_spot_reproduces_pre_fix_and_is_closed_for_all_three_gates():
    """Reproduces the live COUNT-CHANGES flap end to end, through export_only() -- the function stage1_tally actually
    calls -- for every gate sharing the blind spot (drop_unswept, drop_pc_unchecked, drop_deck_failed):
    (a) PRE-FIX repro: before the gate runs, the pending record (routed False, an allowed soft-label reason) is
        wrongly admitted by export_only() on the label alone -- exactly the state the old
        `if not result.get("routed"): return` guard left untouched, because routed was False.
    (b) POST-FIX: once the (now hash_bound-gated) function runs, it stamps the real blocker and export_only()
        correctly refuses the same record, independent of what routed happened to be a moment earlier.
    (c) no regression: a record that is already routed=True (the path that always worked) is refused exactly as
        before the fix."""
    held = (frozenset(), frozenset())

    pin_pair = _pending(element="kv3_hub_top")
    assert S.export_only(pin_pair, held) is True                         # (a) the bug: admitted while still pending
    T.drop_unswept(pin_pair, {}, swept={})
    assert pin_pair["reason"] == T.NO_PIN_PAIR and pin_pair["routed"] is False
    assert S.export_only(pin_pair, held) is False                        # (b) fixed

    pc_clock = _pending(element="kv3_pc__cl1__r8")
    assert S.export_only(pc_clock, held) is True
    T.drop_pc_unchecked(pc_clock, passed=set())
    assert "pcc / pcf clock pin check" in pc_clock["reason"] and pc_clock["routed"] is False
    assert S.export_only(pc_clock, held) is False

    deck = _pending(element="col_b")
    assert S.export_only(deck, held) is True
    T.drop_deck_failed(deck, failed={deck["odb_sha256"]})
    assert "C-ROUTE-DRC-REAL" in deck["reason"] and deck["routed"] is False
    assert S.export_only(deck, held) is False

    for already_routed, call in (
        (_pending(element="kv3_hub_top", routed=True, reason=""), lambda r: T.drop_unswept(r, {}, swept={})),
        (_pending(element="kv3_pc__cl1__r8", routed=True, reason=""), lambda r: T.drop_pc_unchecked(r, passed=set())),
        (_pending(element="col_b", routed=True, reason=""), lambda r: T.drop_deck_failed(r, failed={r["odb_sha256"]})),
    ):
        call(already_routed)
        assert already_routed["routed"] is False and S.export_only(already_routed, held) is False    # (c) unchanged


def test_a_signoff_promoted_record_still_gets_its_mandatory_checks():
    """Found on review of this very fix (12-15): nest() runs BEFORE drop_unswept / drop_pc_unchecked / drop_deck_failed and
    promotes any signed_off record to routed=True whenever its _routed_reason failure is not one of nest.CONFLICT's
    contradicting reasons -- e.g. a signed-off record missing the post-12-08 pin-metal check, which _routed_reason rejects
    BEFORE it ever reaches the line that sets hash_bound.  A hash_bound-ONLY guard (an earlier draft of this fix) would then
    wrongly skip the mandatory pin-pair check on a record nest() had already counted as ROUTED -- exactly the state the
    ORIGINAL `if not result.get("routed")` guard correctly caught, pre-fix.  The fix must cover both windows:
    _mandatory_evidence_candidate(c) = hash_bound OR routed (routed_tier.py)."""
    rec = dict(generated="2026-12-10T00:00:00", pg_connectivity=dict(macros=2), name="kv3_pc_x")
    row = dict(die="qwen_kvsys", element="kv3_pc__cl1__r8", record="a" * 64, sha256="b" * 64, status="ARCHIVED", db="x")
    c = T.classify_record(rec, row, clean=True)
    assert c["signed_off"] is True and c["routed"] is False and c["hash_bound"] is False      # pin-metal-missing, pre-nest
    assert "pin-metal check" in c["reason"]
    T.nest(c)
    assert c["routed"] is True and c["hash_bound"] is False and c["tier_basis"] == "SIGNOFF"  # nest promoted it anyway
    T.drop_unswept(c, rec, swept={})                                                           # database never pin-pair-swept
    assert c["routed"] is False and c["reason"] == T.NO_PIN_PAIR                               # must still be caught


def test_a_more_specific_exclusion_is_never_clobbered_by_a_later_mandatory_gate():
    """Found on the SECOND review pass of this fix (12-15): _mandatory_evidence_candidate's `hash_bound or routed` does
    not, by itself, know that an EARLIER gate (drop_known_short, drop_path_held, drop_wrong_outline's UNREAD branch) has
    already made a final, more specific exclusion call -- hash_bound (a structural fact from classify_record) is never
    cleared by those holds, so a later gate re-fired and overwrote e.g. "known short (...)" with "no pin-pair scan of
    this database", or "HOLD row ..." with the merged-deck reason, erasing the real diagnosis (export_only()'s
    accept/reject outcome happened to be unaffected since neither overwritten reason was allow-listed either way, but
    the displayed root cause was wrong).  Fixed with the `excluded` flag: every demoting gate stamps it, and
    _mandatory_evidence_candidate refuses to re-fire once it is set."""
    known_short = dict(record="a" * 64, odb_sha256="b" * 64, hash_bound=True, routed=True, signed_off=False, excluded=False)
    T.drop_known_short(known_short, (set(), {"b" * 64}), {})
    assert known_short["excluded"] is True and "known short" in known_short["reason"]
    T.drop_unswept(known_short, {}, swept={})                             # no pin-pair sweep evidence either -- must not matter
    assert "known short" in known_short["reason"], known_short["reason"]  # NOT overwritten with NO_PIN_PAIR


def test_outline_and_diebay_gates_also_run_in_the_pending_window():
    """THIRD review pass (12-15): drop_wrong_outline's UNREAD branch and drop_diebay_unread were left gating on plain
    `routed`, correct only because their own reason text happens to be in stage1_tally.EXPORT_ONLY_OK's allow-list today
    -- a fragile, cross-file assumption, not a property of this file.  Now uniformly on _mandatory_evidence_candidate,
    like the other three, so correctness no longer depends on what a separate file's allow-list currently contains."""
    pending_outline = dict(die="s81", element="leaf__t3", odb_sha256="a" * 64, hash_bound=True, routed=False,
                           excluded=False, signed_off=False, reason="router DRC count from 5_2_route.json not recorded")
    outlines = ({("S81", "leaf__t3"): (10.0, 10.0)}, {}, [])
    T.drop_wrong_outline(pending_outline, {}, outlines)
    assert pending_outline["routed"] is False and pending_outline["reason"] == "outline of this database not read"

    pending_diebay = dict(die="s81", element="leaf", odb_sha256="b" * 64, hash_bound=True, routed=False,
                          excluded=False, signed_off=False, reason="router DRC count from 5_2_route.json not recorded")
    T.drop_diebay_unread(pending_diebay, {("S81", "leaf"): {"c" * 64}}, set())
    assert pending_diebay["routed"] is False and "stage-1 die-bay read-back" in pending_diebay["reason"]

    path_held = dict(die="s81", element="u", src="h:/kit/signoff/signoff.json", odb_sha256="c" * 64,
                      hash_bound=True, routed=True, signed_off=False, excluded=False)
    T.drop_path_held(path_held, {"INDEX:s81/u/"})
    assert path_held["excluded"] is True and "HOLD row" in path_held["reason"]
    T.drop_deck_failed(path_held, failed={"c" * 64})                      # deck-failed too -- must not matter either
    assert "HOLD row" in path_held["reason"], path_held["reason"]         # NOT overwritten with the merged-deck reason


def test_tally_no_longer_grants_stage1_to_a_no_pin_pair_scan_record(monkeypatch):
    """end-to-end reproduction of the bug: a unit whose only candidate record was dropped by drop_unswept (routed_evidence=False,
    reason NO_PIN_PAIR) must not reach stage1=yes through the export_only() fallback."""
    monkeypatch.setattr(S, "plan_units", lambda cache: {S.DIES[0][0]: {"u": dict(names=["u"], signed=False, composed=False, unmatched=False, kind="type")}})
    c = dict(die=S.DIES[0][0], element="u", record="a" * 64, odb_sha256="b" * 64, routed=False, routed_evidence=False, source="INDEX",
             reason="no pin-pair scan of this database")
    assert S.tally([c], {})[0]["stage1"] == "no"


# DECK-MARK 12-15: a merged-deck FAIL made only of spacing / width / via-enclosure markers is a stage-1 MARK and a sign-off HOLD; a
# landing open, a short or any open still holds stage 1 (OWNER 12-06 stages + four tiers, 12-09 marks, 11-30 merged DRC for sign-off).
CLEAN_LANDING = "landing check: 0 parent shapes on a macro pin of another net; 0 macro pins whose net never reaches the real pin metal"
SPACING_NO_LANDING = ("merged_drc_record.py --need-all-cores --landing-check run 2026-12-15 on epyc10 (shared cache), "
                      "col_h9_r1__t1__cl49d7a23e__pv6c1e320a: 19 new markers at hard cores {'V4.M5.AUX.2': 2, 'V4.S.1-2-3': 15, 'M4.W.3': 2}")
SPACING = SPACING_NO_LANDING + "; " + CLEAN_LANDING                                  # the form merged_drc_record writes from 12-15
WIDE = "col_x: 264 new markers at hard cores {'M4.S.5': 182, 'M5.S.5': 66, 'V4.M5.AUX.2': 2, 'V4.S.1-2-3': 12, 'M4.W.3': 2}; " + CLEAN_LANDING
LANDING_OPEN = ("merged_drc_record.py --need-all-cores --landing-check run 2026-12-15 on epyc10, col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f: "
                "0 parent shapes on a macro pin of another net; 1 macro pins whose net never reaches the real pin metal")
SHORT = "col_y: 47 new markers at hard cores {'V4.S.1-2-3': 42, 'SHORT.M5': 1, 'V4.M5.AUX.2': 3, 'M4.W.3': 1}"


def _counter(*shas, die="s81", unit="col_a"):
    """a counter cache whose own signed records of the unit stand on these databases (None = a record without a database sha)"""
    return {"plans": {"p": {"die": die, "signed_types": {unit: ["h:/r%d/signoff.json SIGNED-NO-TAG" % i for i in range(len(shas))]}}},
            "signed_records": [{"path": "/r%d/signoff.json" % i, "scan_host": "h", "odb_sha": x} for i, x in enumerate(shas)]}


def _deck(tmp_path, rows):
    (tmp_path / "COLUMN-DECK.tsv").write_text("# db_sha256 PASS|FAIL|OPEN note\n" + "".join("%s\t%s\t%s\n" % r for r in rows))
    return T.column_deck_classes(tmp_path)


def test_deck_row_classes():
    assert T.deck_row_class("FAIL", SPACING)[0] == "MARK" and T.deck_row_class("FAIL", WIDE)[0] == "MARK"
    assert T.deck_row_class("FAIL", "3 new markers at hard cores {'M4.S.3': 2, 'V4.S.1-2-3': 1}; " + CLEAN_LANDING)[0] == "MARK"
    assert T.deck_row_class("FAIL", LANDING_OPEN)[0] == "HOLD"
    assert T.deck_row_class("FAIL", SHORT + "; " + CLEAN_LANDING)[0] == "HOLD"
    assert T.deck_row_class("FAIL", "MDRC-CORES 12-09: 493 gating markers + open pin u_u_s12 q5[28]")[0] == "HOLD"
    assert T.deck_row_class("FAIL", "27 gating markers (V4.S.1-2-3 21, M4.W.3 3) + 1 open pin u_u_bn5 d_r1[11]; 0 wrong-net")[0] == "HOLD"
    assert T.deck_row_class("FAIL", "60 real non-SHORT gating markers {'V4.S.1-2-3': 54}; 1190 SHORT.M4 UNRESOLVED")[0] == "HOLD"
    assert T.deck_row_class("FAIL", "4 new markers at hard cores {'M4.OFFGRID.1': 3, 'M4.S.5': 1}; " + CLEAN_LANDING)[0] == "HOLD"
    assert T.deck_row_class("FAIL", "27 gating markers")[0] == "HOLD"                 # classes not readable: never taken as spacing-only
    assert T.deck_row_class("FAIL", "0 new markers at hard cores {'M4.S.5': 0}; " + CLEAN_LANDING)[0] == "HOLD"
    assert T.deck_row_class("OPEN", "MDRC-CORES 12-09 landing: open pin u_u_bn5 d_r1[11]")[0] == "HOLD"
    assert T.deck_row_class("OPEN", "MDRC-CORES 12-09 FULL-PINNED landing only (pv1)") == (None, "")      # provisional, unchanged
    assert T.deck_row_class("PASS", SPACING) == (None, "")
    assert T.deck_row_class("UNVERIFIABLE", SPACING) == (None, "") and T.deck_row_class("ERROR", SPACING) == (None, "")   # as on main
    assert T.deck_landing_clean(SPACING) and not T.deck_landing_clean(SPACING_NO_LANDING) and not T.deck_landing_clean(LANDING_OPEN)


# independent review of PR 29 (adv29.py): every one of these was MARK on the first head and HELD on main; they hold again
ADVERSARIAL = [
    "4 new markers at hard cores {'V4.S.1-2-3': 3, 'SHORT_M5': 1}",
    "1 new markers at hard cores {'M4.S.SHORT': 1}",
    "1 new markers at hard cores {'M4.S.short_a': 1}",
    "1 new markers at hard cores {'V4.S.open_via': 1}",
    "1 new markers at hard cores {'M4.A.1': 1}",
    SPACING_NO_LANDING + "; 2 wrong net pins",
    SPACING_NO_LANDING + "; 3 floating pins",
    SPACING_NO_LANDING + "; 2 pins unconnected",
    SPACING_NO_LANDING + "; 12 UNRESOLVED",
    SPACING_NO_LANDING + "; 0 shorts of 9 resolved, 9 unresolved",
    SPACING_NO_LANDING + "; 10 open pins",
    SPACING_NO_LANDING + "; no open pins measured",
    SPACING_NO_LANDING + "; LVS mismatch on net clk",
    "3 new markers at hard cores {'M4.S.1': 2, 'M4.S.1': 3}",          # repeated class (a dict literal would keep the last)
    "1 new markers at hard cores {'M4.S.1\\n': 1}",                    # escape inside the class
    "١ new markers at hard cores {'M4.S.1': 1}",                   # non-ASCII digit
    SPACING_NO_LANDING + "; dangling stub on clk",                    # re-review: the remaining text is an allow-list too
    SPACING_NO_LANDING + "; bridged to VDD",
    SPACING_NO_LANDING + "; unrouted clk_t3",
    SPACING_NO_LANDING + "; broken via stack",
    SPACING_NO_LANDING + "; deck truncated at M7",
    SPACING_NO_LANDING + " {'M4.S.1': 1}",
    "19 new markers at hard cores {'V4.M5.AUX.2': 2, 'V4.S.1-2-3': 15, 'M4.W",
    "18 new markers at hard cores {'V4.M5.AUX.2': 2, 'V4.S.1-2-3': 15, 'M4.W.3': 2}",                 # counts do not add up
]


def test_anything_not_in_the_allow_list_holds():
    for extra in ADVERSARIAL:
        assert T.deck_row_class("FAIL", extra + "; " + CLEAN_LANDING)[0] == "HOLD", extra
    assert T.deck_row_class("FAIL", SPACING + "; 10 macro pins whose net never reaches")[0] == "HOLD"
    assert T.deck_row_class("FAIL", SPACING_NO_LANDING + "; landing check: open pins not measured (no real pin metal checked)")[0] == "HOLD"
    assert T.deck_row_class("fail", "1 new markers at hard cores {'M4.S.5': 1}; " + CLEAN_LANDING)[0] == "HOLD"
    assert T.deck_row_class("FAIL", SPACING, withdrawn=True)[0] == "HOLD"


def test_a_newer_provisional_open_row_after_a_mark_holds(tmp_path):
    """PR 29 review row (d): a provisional pinned landing-only OPEN row newer than a spacing-only MARK row holds the database; the same row
    older than the mark, a withdrawn one, or one on another database keeps the 12-10 carve-out unchanged"""
    a, b = "a" * 64, "b" * 64
    prov = "MDRC-CORES 12-16 FULL-PINNED landing only (pv1, family F1; counted builds): 2 open pins on cfg7_seq"
    pinned = "MDRC-CORES 12-16 PINNED-BUILDS landing only, supersedes the earlier landing row (pv1)"
    for rows, wd, want in (
            ([(a, "FAIL", SPACING), (a, "OPEN", prov)], "", "held"),
            ([(a, "FAIL", SPACING), (a, "OPEN", pinned)], "", "held"),
            ([(a, "FAIL", SPACING_NO_LANDING), (a, "FAIL", SPACING), (a, "OPEN", prov)], "", "held"),
            ([(a, "OPEN", prov), (a, "FAIL", SPACING)], "", "marked"),                      # older than the mark: carve-out unchanged
            ([(a, "FAIL", SPACING), (a, "OPEN", prov)], a, "held"),                         # withdrawn: the FAIL itself holds, as before
            ([(a, "FAIL", SPACING), (b, "OPEN", prov)], "", "marked"),                      # another database's row
            ([(a, "OPEN", prov)], "", "none"),                                              # no mark: carve-out unchanged
            ([(a, "PASS", ""), (a, "OPEN", prov)], "", "none"),                             # unmarked (PASS): carve-out unchanged (owner ruling)
            # code review of #39: a MARK that only completes an INCOMPLETE row of the same deck run is that older run: a newer OPEN holds
            ([(a, "FAIL", SPACING_NO_LANDING), (a, "OPEN", prov), (a, "FAIL", SPACING)], "", "held"),
            # ... while a fresh clean landing written after the OPEN row (same deck markers, new MARK row) clears it again
            ([(a, "FAIL", SPACING), (a, "OPEN", prov), (a, "FAIL", SPACING + " rerun")], "", "marked"),
            # review of #39 round 2: the incomplete row dates only the mark that completes it; a later genuine re-run with the same marker
            # counts is dated by itself and clears the hold
            ([(a, "FAIL", SPACING_NO_LANDING), (a, "FAIL", SPACING), (a, "OPEN", prov), (a, "FAIL", SPACING + " rerun")], "", "marked"),
            ([(a, "FAIL", SPACING_NO_LANDING), (a, "FAIL", SPACING), (a, "OPEN", prov)], "", "held")):
        (tmp_path / "COLUMN-DECK-WITHDRAWN.tsv").write_text(wd and wd + "\twrong core build\n")
        held, marked = _deck(tmp_path, rows)
        assert ("held" if a in held else "marked" if a in marked else "none") == want, rows
        assert b not in held
    (tmp_path / "COLUMN-DECK-WITHDRAWN.tsv").write_text("")
    held, _ = _deck(tmp_path, [(a, "FAIL", SPACING), (a, "OPEN", prov)])
    assert held[a] == "provisional landing OPEN row newer than the spacing-only deck mark"


def test_raw_row_shapes_hold(tmp_path):
    """re-review (adv29r2): a tab inside the note, unknown verdict spellings and an upper-case sha never slip past the hold"""
    a = "a" * 64
    for row in ("%s\tFAIL\t%s\t1 open pin x\n" % (a, SPACING), "%s\tFAILED\t%s\n" % (a, LANDING_OPEN), "%s\tLANDING_FAIL\tx\n" % a,
                "%s\topen\tlanding: open pin x\n" % a, "%s\tFAIL\t%s\n" % (a.upper(), LANDING_OPEN), "%s \tFAIL\t%s\n" % (a, LANDING_OPEN)):
        (tmp_path / "COLUMN-DECK.tsv").write_text(row)
        held, marked = T.column_deck_classes(tmp_path)
        assert a in held and not marked, row


def test_landing_fail_rows_hold_and_the_clean_landing_must_be_in_the_same_row(tmp_path):
    a = "a" * 64
    open1 = "landing check: 0 parent shapes on a macro pin of another net; 1 macro pins whose net never reaches the real pin metal; merged deck not run"
    import tally_marks as M
    for rows, wd, want, marks_say in (
            ([(a, "LANDING-FAIL", open1)], (), "held", "LANDING-FAIL"),
            ([(a, "PASS", ""), (a, "LANDING-FAIL", open1)], (), "held", "LANDING-FAIL"),
            ([(a, "FAIL", SPACING), (a, "LANDING-FAIL", open1)], (), "held", "LANDING-FAIL"),
            ([(a, "PASS", CLEAN_LANDING), (a, "FAIL", SPACING_NO_LANDING)], (a,), "held", "FAIL"),
            ([(a, "UNVERIFIABLE", CLEAN_LANDING), (a, "FAIL", SPACING_NO_LANDING)], (), "held", "FAIL"),
            ([(a, "ERROR", CLEAN_LANDING), (a, "FAIL", SPACING_NO_LANDING)], (), "held", "FAIL"),
            ([(a, "FAIL", SPACING), (a, "FAIL", SPACING_NO_LANDING + "; " + open1)], (), "held", "FAIL"),
            ([(a, "FAIL", SPACING), (a, "OPEN", "landing: open pin x")], (), "held", "OPEN"),
            ([(a, "FAIL", SPACING_NO_LANDING + "; " + open1), (a, "PASS", "")], (), "held", "PASS"),
            ([(a, "FAIL", SPACING)], (), "marked", "FAIL")):
        (tmp_path / "COLUMN-DECK-WITHDRAWN.tsv").write_text("".join(w + "\twrong core build\n" for w in wd))
        held, marked = _deck(tmp_path, rows)
        assert ("held" if a in held else "marked" if a in marked else "none") == want, rows
        assert M.column_deck(tmp_path).get(a) == marks_say, rows


def test_spacing_only_deck_fail_needs_a_stated_clean_landing(tmp_path):
    """the 12-15 hub rows name the spacing markers only: merged_drc_record left the landing open out of a deck FAIL's why (13 of 15 such
    databases had 1-3 opens in landing.json).  Without a clean landing stated in the same row the database stays held."""
    a, b, c_ = "a" * 64, "b" * 64, "c" * 64
    held, marked = _deck(tmp_path, [(a, "FAIL", SPACING_NO_LANDING), (b, "FAIL", SPACING), (c_, "FAIL", SPACING_NO_LANDING + "; " + LANDING_OPEN)])
    assert held[a].startswith("deck FAIL, no clean landing stated for this deck run") and set(marked) == {b} and c_ in held
    # the old row of the same deck run (identical markers) is completed by a later row stating its clean landing; a different run is not
    d, e = "d" * 64, "e" * 64
    other_run = SPACING.replace("'V4.S.1-2-3': 15", "'V4.S.1-2-3': 14").replace("19 new markers", "18 new markers")
    held, marked = _deck(tmp_path, [(d, "FAIL", SPACING_NO_LANDING), (d, "FAIL", SPACING), (e, "FAIL", SPACING_NO_LANDING), (e, "FAIL", other_run)])
    assert set(marked) == {d} and e in held


def test_spacing_only_deck_fail_keeps_stage1_with_a_mark_and_holds_signoff(tmp_path, monkeypatch):
    a = "a" * 64
    held, marked = _deck(tmp_path, [(a, "FAIL", SPACING)])
    assert T.column_deck_failed(tmp_path) == set() and set(marked) == {a}
    c = dict(die="s81", element="col_a", record="r" * 64, odb_sha256=a, source="INDEX", plan="current", hash_bound=True, routed=True,
             routed_evidence=True, routed_drc=True, routed_drc_evidence=True, routed_timing=False, signed_off=True, tier=T.SO, reason="")
    T.drop_deck_failed(c, held, marked)
    assert (c["routed"], c["routed_evidence"], c["routed_drc"], c["signed_off"], c["tier"]) == (True, True, False, False, "ROUTED")
    assert c["deck_mark"].startswith("merged deck FAIL, spacing/width/enclosure only (M4.W.3 2, V4.M5.AUX.2 2, V4.S.1-2-3 15)")
    monkeypatch.setattr(S, "plan_units", lambda cache: {"s81": {"col_a": dict(names=["col_a"], signed=True, composed=False, unmatched=False, kind="type")}})
    row = S.tally([c], _counter(a))[0]
    assert (row["stage1"], row["basis"], row["signed"]) == ("yes", S.EVIDENCE, "no")          # stage 1 kept, sign-off held
    import tally_marks as M
    M.apply([row], tmp_path)
    assert "merged deck FAIL, spacing" in row["mdrc_recheck"] and "not run" not in row["mdrc_recheck"]
    assert [k for k, _ in M.mark_classes(row)] == ["merged-deck-fail-spacing"] and M.no_valid_deck_count([row]) == 1


def test_spacing_only_deck_fail_no_longer_drops_routed_through_the_old_entry_points(tmp_path):
    """the behaviour through the functions main already had: column_deck_failed() + drop_deck_failed(c, failed) of classify_all"""
    a, b = "a" * 64, "b" * 64
    (tmp_path / "COLUMN-DECK.tsv").write_text("%s\tFAIL\t%s\n%s\tFAIL\t%s\n" % (a, SPACING, b, LANDING_OPEN))
    failed = T.column_deck_failed(tmp_path)
    assert failed == {b}
    for sha, routed in ((a, True), (b, False)):
        c = dict(die="s81", element="col_a", record="r" * 64, odb_sha256=sha, source="INDEX", plan="current", hash_bound=True, routed=True,
                 routed_evidence=True, signed_off=False, reason="")
        T.drop_deck_failed(c, failed)
        assert c["routed"] is routed


def test_landing_open_short_or_any_open_still_holds_stage1(tmp_path):
    a, b, c_, d = "a" * 64, "b" * 64, "c" * 64, "d" * 64
    held, marked = _deck(tmp_path, [(a, "FAIL", LANDING_OPEN), (b, "FAIL", SHORT), (c_, "OPEN", "MDRC-CORES 12-09 landing: open pin x"),
                                    (d, "FAIL", SPACING), (d, "OPEN", "MDRC-CORES 12-09 landing: open pin y")])
    assert set(held) == {a, b, c_, d} and marked == {}                  # any holding row of a database holds it, whatever the others say
    for sha in (a, b, c_, d):
        r = dict(die="s81", element="col_a", record="r" * 64, odb_sha256=sha, source="INDEX", plan="current", hash_bound=True, routed=True,
                 routed_evidence=True, signed_off=False, reason="")
        T.drop_deck_failed(r, held, marked)
        assert r["routed"] is False and "C-ROUTE-DRC-REAL" in r["reason"] and "deck_mark" not in r


def test_review_fixes_on_the_deck_mark(tmp_path, monkeypatch):
    """code reviews of PR 29: a stated zero is not a defect; the mark undoes nest()'s sign-off lift and applies to excluded records;
    the sign-off is held when a signed record stands on a deck-FAIL database, kept when another signed record of the unit remains"""
    assert T.deck_row_class("FAIL", "21 new markers at hard cores {'V4.S.1-2-3': 21}; " + CLEAN_LANDING)[0] == "MARK"
    a, b = "a" * 64, "b" * 64
    held, marked = _deck(tmp_path, [(a, "FAIL", SPACING)])
    lifted = dict(die="s81", element="col_a", record="r" * 64, odb_sha256=a, source="INDEX", routed=True, routed_drc=True, routed_timing=True,
                  routed_evidence=True, routed_drc_evidence=False, routed_timing_evidence=False, tier_basis="SIGNOFF", signed_off=True, tier=T.SO)
    T.drop_deck_failed(lifted, held, marked)
    assert (lifted["routed"], lifted["routed_timing"], lifted["signed_off"], lifted["tier"], lifted["tier_basis"]) == (True, False, False, "ROUTED", "EVIDENCE")
    assert lifted["deck_signed"] is True
    excluded = dict(lifted, routed=False, routed_timing=False, routed_evidence=False, excluded=True, signed_off=True, tier=T.SO, deck_mark="")
    T.drop_deck_failed(excluded, held, marked)
    assert (excluded["signed_off"], excluded["tier"]) == (False, T.NONE) and excluded["deck_mark"]
    monkeypatch.setattr(S, "plan_units", lambda cache: {"s81": {"col_a": dict(names=["col_a"], signed=True, composed=False, unmatched=False, kind="type")}})
    clean_signed = dict(die="s81", element="col_a", record="c" * 64, odb_sha256=b, source="INDEX", routed_evidence=True, signed_off=True,
                        generated="2026-12-01")
    marked_rec = dict(lifted, generated="2026-12-15", routed_timing_evidence=True)
    row = S.tally([marked_rec, clean_signed], _counter(a, b))[0]
    assert row["odb_sha256"] == a and row["deck_mark"] and row["signed"] == "yes"          # cites the marked database, signed on the clean one
    assert S.tally([marked_rec], _counter(a))[0]["signed"] == "no"
    assert S.tally([marked_rec], _counter(b))[0]["signed"] == "yes"                         # the counter signs the unit on another database
    assert S.tally([marked_rec], _counter(a, None))[0]["signed"] == "yes"                   # a counter record of unknown database: kept
    assert S.tally([marked_rec], {})[0]["signed"] == "yes"                                  # no counter record named: nothing to hold


def test_an_electrical_hold_drops_the_signed_tier_too(tmp_path, monkeypatch):
    """review of PR 29 (pre-existing on main): the hold path kept SIGNED-OFF on a held database while the milder mark dropped it"""
    a, b = "a" * 64, "b" * 64
    held, marked = _deck(tmp_path, [(a, "FAIL", SPACING), (b, "FAIL", LANDING_OPEN)])
    rec_b = dict(die="s81", element="col_a", record="c" * 64, odb_sha256=b, source="INDEX", plan="current", hash_bound=True, routed=True,
                 routed_evidence=True, signed_off=True, tier=T.SO, reason="", generated="2026-12-01")
    T.drop_deck_failed(rec_b, held, marked)
    assert (rec_b["routed"], rec_b["signed_off"], rec_b["tier"], rec_b["deck_signed"]) == (False, False, T.NONE, True)
    excluded = dict(rec_b, excluded=True, hash_bound=False, routed=False, signed_off=True, tier=T.SO, reason="known short")
    T.drop_deck_failed(excluded, held, marked)
    assert (excluded["signed_off"], excluded["tier"], excluded["reason"]) == (False, T.NONE, "known short")
    rec_a = dict(die="s81", element="col_a", record="m" * 64, odb_sha256=a, source="INDEX", plan="current", hash_bound=True, routed=True,
                 routed_evidence=True, routed_timing_evidence=True, signed_off=False, reason="", generated="2026-12-15")
    T.drop_deck_failed(rec_a, held, marked)
    monkeypatch.setattr(S, "plan_units", lambda cache: {"s81": {"col_a": dict(names=["col_a"], signed=True, composed=False, unmatched=False, kind="type")}})
    row = S.tally([rec_a, rec_b], _counter(b))[0]
    assert (row["stage1"], row["signed"], bool(row["deck_mark"])) == ("yes", "no", True)


def test_a_signed_record_still_in_the_store_keeps_the_signoff(tmp_path, monkeypatch):
    """re-review of PR 29 (blocker): an old exported signed record on a held database plus the CURRENT signed record on a clean database
    that is still in the signed store (source STORE, not exported) -> the unit stays signed; only the counter's own records decide"""
    a, b = "a" * 64, "b" * 64
    held, marked = _deck(tmp_path, [(a, "FAIL", LANDING_OPEN)])
    old = dict(die="s81", element="col_a", record="o" * 64, odb_sha256=a, source="INDEX", plan="current", hash_bound=True, routed=True,
               routed_evidence=True, signed_off=True, tier=T.SO, reason="", generated="2026-12-01")
    store = dict(die="s81", element="col_a", record="s" * 64, odb_sha256=b, source="STORE", routed=True, routed_evidence=True, signed_off=True,
                 tier=T.SO, reason="", generated="2026-12-14")
    for c in (old, store):
        T.drop_deck_failed(c, held, marked)
    assert old["signed_off"] is False and store["signed_off"] is True
    monkeypatch.setattr(S, "plan_units", lambda cache: {"s81": {"col_a": dict(names=["col_a"], signed=True, composed=False, unmatched=False, kind="type")}})
    assert S.tally([old, store], _counter(b))[0]["signed"] == "yes"
    assert S.tally([old, store], _counter(a, b))[0]["signed"] == "yes"
    assert S.tally([old, store], _counter(a))[0]["signed"] == "no"


def test_landing_fail_index_hold_resolves(tmp_path):
    import merged_drc_gate as G
    o = "e" * 64
    (tmp_path / "MERGED-DRC.tsv").write_text("\t".join([o, "r" * 64, "-", "S81", "col_a", "LANDING-FAIL", "x", "2026-12-15"]) + "\n")
    (tmp_path / "DNC.tsv").write_text("INDEX:S81/col_a/\tHOLD\tKNOWN-DEFECT[C-MERGED-DRC]: col_a: landing\t2026-12-15\n")
    assert o in G.index_held_by_key(tmp_path / "DNC.tsv", tmp_path / "MERGED-DRC.tsv")["INDEX:S81/col_a/"]
    assert G.mgd_needed({"checks": {"merged_gds_drc": {"verdict": "LANDING-FAIL"}}, "generated": "2026-01-01T00:00:00"})


def test_landing_fail_is_a_decisive_non_pass_and_still_holds(tmp_path):
    """deck not run + landing open (merged_drc_record LANDING-FAIL) is recorded apart from FAIL but supersedes an earlier PASS and writes
    the same C-MERGED-DRC hold row"""
    import merged_drc_gate as G
    import merged_drc_queue as Q
    o = "e" * 64
    rows = [[o, "r1", "h:/d", "S81", "col_a", "PASS", "", "2026-12-14"], [o, "r1", "h:/d", "S81", "col_a", "LANDING-FAIL", "x", "2026-12-15"]]
    assert G.latest_verdicts(rows)[o][5] == "LANDING-FAIL"
    p = tmp_path / "MERGED-DRC.tsv"
    p.write_text("".join("\t".join(r) + "\n" for r in rows))
    assert G.load_passed(p) == set()
    u = dict(where="h:/d", die="S81", element="col_a", odb_sha=o, record="r1")
    line = Q.dnc_line(u, {"verdict": "LANDING-FAIL", "deck": "NOT-RUN", "why": "landing check: 0 parent shapes; 1 macro pins"}, "2026-12-15")
    assert "\tHOLD\t" in line and "merged deck NOT-RUN" in line and "DRC of its own DEF FAILS" not in line


def test_marks_to_clear_handles_the_spacing_deck_fail_class_and_survives_unknown_classes(monkeypatch, capsys):   # hub publisher KeyError 12-15
    import tally_marks as M
    rows = [dict(die="S81", unit="col_a", stage1="yes", signed="no", equivalence="PENDING", owner="-",
                 mdrc_recheck="merged deck FAIL, spacing/width/enclosure only (M4.W.3 2): routed, not routed+DRC, sign-off held"),
            dict(die="KV", unit="k", stage1="yes", signed="no", equivalence="PENDING", owner="o1", router_drc="router DRC 3")]
    text, summ, cnt = M.marks_to_clear(rows)
    line = [l for l in text.split("\n") if "\tmerged-deck-fail-spacing\t" in l][0].split("\t")
    assert (line[4], line[5]) == ("MDRC-CORES", "ECO") and cnt[("S81", "merged-deck-fail-spacing")] == 1
    real = M.mark_classes
    monkeypatch.setattr(M, "mark_classes", lambda r: real(r) + [("brand-new-class", "x")])
    monkeypatch.setattr(M, "_warned", set())
    text, summ, cnt = M.marks_to_clear(rows)                       # no KeyError: the publish goes on
    assert cnt[("S81", "brand-new-class")] == 1 and cnt[("KV", "router-DRC>0")] == 1
    assert "S81\tbrand-new-class\t1\tunclassified" in summ
    assert capsys.readouterr().err.count("brand-new-class") == 1     # logged once, not per row


RECORD_DRC = "record DRC rule FAIL: 14 real DRC candidate(s) (class A 576, class B 0) of 691 markers (router 0)"


def _publish(coord, items):
    """the real publish path (S.write) on a copy of the inputs under `coord`; returns (rows, lanes)"""
    seed_required_ledgers(coord)
    cache = Path(coord) / "c.json"
    cache.write_text(json.dumps(CACHE))
    return S.write(items, cache, coord, "now"), Path(coord) / "lanes"


def test_record_drc_mark_goes_through_the_real_publish_path_and_changes_no_count(tmp_path):
    """COUNT-AUDIT (t15): 187 counted records fail their own DRC rule with no mark.  Test-new-classes-live (#29): publish a row of the new class through
    S.write, on a copy of the inputs, and require the published numbers to be the same as without it"""
    src = "x:/ECTLK/q3__302.4x172.8/signoff.json"
    base, lanes0 = _publish(tmp_path / "before", [item("mod_d", src=src)])
    rows, lanes1 = _publish(tmp_path / "after", [item("mod_d", src=src, record_drc=RECORD_DRC)])
    d = by_unit(rows)["d"]
    assert d["record_drc"] == RECORD_DRC and d["stage1"] == "yes"
    count = lambda rs: (sum(r["stage1"] == "yes" for r in rs), sum(r["signed"] == "yes" for r in rs))
    assert count(rows) == count(base)                                                      # a mark, no count change
    assert "record-DRC-rule FAIL" in (lanes1 / "MARKS-TO-CLEAR.tsv").read_text()
    assert "record-DRC-rule FAIL" not in (lanes0 / "MARKS-TO-CLEAR.tsv").read_text()
    head = lambda lanes: [ln for ln in (lanes / "PUBLISHED-COUNT.txt").read_text().splitlines() if ln.startswith("SIGNED OFF") or ln.startswith("ROUTED, stage 1")]
    assert head(lanes1) == head(lanes0) and head(lanes1)                                     # PUBLISHED-COUNT written, headline identical
    assert "record_drc" in (lanes1 / "STAGE1-TALLY.tsv").read_text().splitlines()[1].split("\t")
    assert "KV\td\ttype\tyes" in (lanes1 / "STAGE1-TALLY.tsv").read_text()


def test_record_drc_is_a_mark_column_and_has_a_fix_route():
    import tally_marks as M
    assert "record_drc" in M.MARK_COLS and "record_drc" in M.COLS
    assert M.is_marked(dict(record_drc=RECORD_DRC)) if hasattr(M, "is_marked") else M.mark_classes(dict(record_drc=RECORD_DRC))
    assert ("record-DRC-rule FAIL", RECORD_DRC) in M.mark_classes(dict(record_drc=RECORD_DRC))
    assert M.class_fix("record-DRC-rule FAIL") != M.UNCLASSIFIED
    nm = "record DRC NOT MEASURED: PermissionError"                          # #178 review F3: an infrastructure failure is its own class, a re-run not a repair
    assert ("record-DRC-NOT-MEASURED", nm) in M.mark_classes(dict(record_drc=nm))
    assert M.class_fix("record-DRC-NOT-MEASURED")[0] == "check-only" and M.class_fix("record-DRC-NOT-MEASURED") != M.UNCLASSIFIED


def test_counted_bytes_gone_census_rows_through_the_real_publish_path(tmp_path):
    """12-18: every class of evidence row goes through S.write on a copy of the inputs: a census zero-copy row marks (+1 'signed units with no database'),
    a row with no census date/method does not, the legacy S81 list no longer does, an absent sha is not checked; no count ever moves"""
    sha = "5" * 64
    CENS = "2026-12-18\tfleet+rtx-pro+AGIdock, size then sha256\t0"
    head = "die\tunit\tsha256\treason\tcensus_date\tmethod\tverified_copies\n"
    base, lanes0 = _publish(tmp_path / "base", [item("a", odb_sha256=sha)])
    assert (lanes0 / "evidence" / "COUNTED-BYTES-GONE.tsv").read_text().startswith("# seeded")                      # a required ledger: it exists, the publish does not touch it
    count = lambda rs: (sum(r["stage1"] == "yes" for r in rs), sum(r["signed"] == "yes" for r in rs))
    nodb = lambda lanes: [ln for ln in (lanes / "PUBLISHED-COUNT.txt").read_text().splitlines() if "signed units with no database" in ln][0]
    cases = {"census": head + "KV\ta\t%s\tzero verified copies\t%s\n" % (sha, CENS), "no-census-columns": head + "KV\ta\t%s\tverified absent (test)\n" % sha,
             "other-sha": head + "KV\ta\t%s\tzero verified copies\t%s\n" % ("6" * 64, CENS),
             "has-copies": head + "KV\ta\t%s\tcensus found copies\t2026-12-18\tfleet\t3\n" % sha}
    got = {}
    for name, text in cases.items():
        d = tmp_path / name
        seed_required_ledgers(d)
        (d / "lanes" / "evidence").mkdir(parents=True, exist_ok=True)
        (d / "lanes" / "evidence" / "COUNTED-BYTES-GONE.tsv").write_text(text)
        rows, lanes = _publish(d, [item("a", odb_sha256=sha)])
        got[name] = (by_unit(rows)["a"]["bytes_gone"], lanes, rows)
        assert count(rows) == count(base)                                                                         # never a count change
    assert got["census"][0].startswith("counted bytes have zero verified copies: zero verified copies [census 2026-12-18")
    assert got["no-census-columns"][0] == "" and got["other-sha"][0] == "" and got["has-copies"][0] == ""      # a row that says the bytes exist never marks                                         # not checked is never gone
    assert "counted-bytes-not-found" in (got["census"][1] / "MARKS-TO-CLEAR.tsv").read_text()
    assert "counted-bytes-not-found" not in (got["other-sha"][1] / "MARKS-TO-CLEAR.tsv").read_text()
    assert "evidence/COUNTED-BYTES-GONE.tsv" in S.PUBLISH_INPUTS                                                   # its hash is in the run header
    assert "signed units with no database 1" in nodb(got["census"][1]) and "signed units with no database 0" in nodb(got["other-sha"][1])
    leg = tmp_path / "legacy"                                                                                       # the legacy 30-row list: read no more
    seed_required_ledgers(leg)
    (leg / "lanes" / "evidence").mkdir(parents=True, exist_ok=True)
    (leg / "lanes" / "evidence" / "S81-SIGNED-DB-GONE-30.tsv").write_text("unit\tsha256\treason\nmod_d\t%s\tfile no longer in AGIdock\n" % sha)
    rows, lanesl = _publish(leg, [item("mod_d", src="x:/ECTLK/q3__302.4x172.8/signoff.json", odb_sha256=sha)])
    assert by_unit(rows)["d"]["bytes_gone"] == "" and "signed units with no database 0" in nodb(lanesl)


def test_grt_layer_mismatch_row_through_the_real_publish_path(tmp_path):
    """test-new-classes-live (#29): a GRT-LAYER-FINDINGS row of the new class goes through S.write on a copy of the inputs: marked, no count change"""
    sha = "6" * 64
    before, lanes0 = _publish(tmp_path / "before", [item("a", odb_sha256=sha)])
    seed_required_ledgers(tmp_path / "after")
    ev = tmp_path / "after" / "lanes" / "evidence"
    ev.mkdir(parents=True, exist_ok=True)
    (ev / "GRT-LAYER-FINDINGS.tsv").write_text("die\tunit\todb_sha256\tfinding\teffective\tgrt_0021\tkit\tchecked\n"
                                              "KV\ta\t%s\tGRT-LAYER-MISMATCH\tM9\tM7\t/srv/kit\tyes\n" % sha)
    after, lanes1 = _publish(tmp_path / "after", [item("a", odb_sha256=sha)])
    a0, a1 = by_unit(before)["a"], by_unit(after)["a"]
    assert a0["grt_layer"] == "" and a1["grt_layer"] == "GRT layer mismatch: router layer M7 vs effective M9 (kit /srv/kit)"
    assert (a0["stage1"], a0["signed"]) == (a1["stage1"], a1["signed"]) == ("yes", "yes")
    assert "grt-layer-mismatch" in (lanes1 / "MARKS-TO-CLEAR.tsv").read_text() and "grt-layer-mismatch" not in (lanes0 / "MARKS-TO-CLEAR.tsv").read_text()
    head = lambda lanes: [ln for ln in (lanes / "PUBLISHED-COUNT.txt").read_text().splitlines() if ln.startswith(("SIGNED OFF", "ROUTED, stage 1"))]
    assert head(lanes1) == head(lanes0) and head(lanes1)
    clean = lambda lanes: [ln for ln in (lanes / "PUBLISHED-COUNT.txt").read_text().splitlines() if ln.startswith("CLEAN ROUTED, NO MARK")][0]
    assert clean(lanes1) != clean(lanes0) and "CLEAN ROUTED, NO MARK: 0 of 1 routed; UNMARKED SIGNED: 0 of 1" in clean(lanes1) and "CLEAN ROUTED, NO MARK: 1 of 1 routed; UNMARKED SIGNED: 1 of 1" in clean(lanes0)   # like every mark: lowers the clean lines only
    assert "grt_layer" in (lanes1 / "STAGE1-TALLY.tsv").read_text().splitlines()[1].split("\t")


def test_grt_layer_summary_line_tells_clean_from_never_checked(tmp_path):
    """R86 P21: the grt_layer column is blank for clean AND never checked; STAGE1-SUMMARY says how many counted databases have a usable verdict (clean / mismatch) and that
    the rest are not checked (no row, or NO-LINE / UNREADABLE): never read as clean"""
    sm, cl, un, nl = "6" * 64, "7" * 64, "8" * 64, "9" * 64
    seed_required_ledgers(tmp_path)
    ev = tmp_path / "lanes" / "evidence"
    ev.mkdir(parents=True, exist_ok=True)
    (ev / "GRT-LAYER-FINDINGS.tsv").write_text("die\tunit\todb_sha256\tfinding\teffective\tgrt_0021\tkit\tchecked\n"
                                              "KV\ta\t%s\tGRT-LAYER-MISMATCH\tM9\tM7\t/srv/kit\tyes\n"
                                              "KV\tb\t%s\tclean\tM9\tM9\t/srv/kit\tyes\n"
                                              "KV\td\t%s\tGRT-LAYER-NO-LINE\t-\t-\t/srv/kit\tyes\n" % (sm, cl, nl))
    rows, lanes = _publish(tmp_path, [item("a", odb_sha256=sm), item("b", odb_sha256=cl), item("c", odb_sha256=un), item("d", odb_sha256=nl)])
    line = [ln for ln in (lanes / "STAGE1-SUMMARY.txt").read_text().splitlines() if ln.startswith("GRT LAYER:")]
    assert line == ["GRT LAYER: checked 2 of 4 counted databases (clean 1, mismatch 1); not checked = no row, never read as clean"]
    assert [by_unit(rows)[u]["grt_layer"] for u in "bcd"] == ["", "", ""]                      # the column stays mark-only
    assert by_unit(rows)["a"]["grt_layer"].startswith("GRT layer mismatch")


def test_the_grt_layer_line_counts_the_same_rows_as_the_other_counted_lines(tmp_path):
    """HBM rows and rows not at stage 1 are not counted databases here either (same filter as WIRE CENSUS / OLD-STACK)"""
    lanes = tmp_path / "lanes"
    (lanes / "evidence").mkdir(parents=True)
    rows = [{"die": "KV", "stage1": "yes", "odb_sha256": "1" * 64}, {"die": "HBM", "stage1": "yes", "odb_sha256": "2" * 64}, {"die": "KV", "stage1": "no", "odb_sha256": "3" * 64}]
    assert S.grt_layer_line(rows, lanes) == "GRT LAYER: checked 0 of 1 counted databases (clean 0, mismatch 0); not checked = no row, never read as clean\n"


def test_a_mismatch_row_wins_over_a_clean_one_in_the_summary(tmp_path):
    sha = "6" * 64
    seed_required_ledgers(tmp_path)
    ev = tmp_path / "lanes" / "evidence"
    ev.mkdir(parents=True, exist_ok=True)
    (ev / "GRT-LAYER-FINDINGS.tsv").write_text("die\tunit\todb_sha256\tfinding\teffective\tgrt_0021\tkit\tchecked\n"
                                              "KV\ta\t%s\tGRT-LAYER-MISMATCH\tM9\tM7\t/srv/kit\tyes\nKV\ta\t%s\tclean\tM9\tM9\t/srv/kit2\tyes\n" % (sha, sha))
    rows, lanes = _publish(tmp_path, [item("a", odb_sha256=sha)])
    assert "GRT LAYER: checked 1 of 1 counted databases (clean 0, mismatch 1)" in (lanes / "STAGE1-SUMMARY.txt").read_text()


def _renamed(cache, old, new):
    c = json.loads(json.dumps(cache))
    p = c["plans"]["p"]
    p["plan_types"] = {(new if k == old else k): v for k, v in p["plan_types"].items()}
    p["signed_types"] = {(new if k == old else k): v for k, v in p["signed_types"].items()}
    return c


def test_a_counted_unit_that_leaves_the_plan_is_logged_and_nothing_is_published(tmp_path):
    """COUNT-AUDIT P0 (12-16 19:05): four counted cores got new ids (pins hash -> file-<name>); the count fell 816 -> 812 with no COUNT-CHANGES row"""
    seed_required_ledgers(tmp_path)
    cache = tmp_path / "c.json"
    cache.write_text(json.dumps(CACHE))
    S.write([], cache, tmp_path, "t1")
    lanes = tmp_path / "lanes"
    before = (lanes / "STAGE1-TALLY.tsv").read_text()
    assert "KV\ta\ttype\tyes" in before
    cache.write_text(json.dumps(_renamed(CACHE, "a", "a_renamed")))
    S.write([], cache, tmp_path, "t2")
    assert (lanes / "STAGE1-TALLY.tsv").read_text() == before                     # not overwritten with the lower number
    assert "KV\ta\t" in (lanes / "COUNT-CHANGES.tsv").read_text() and S.LEFT_PLAN in (lanes / "COUNT-CHANGES.tsv").read_text()
    S.write([], cache, tmp_path, "t3")                                           # a retry does not repeat the row
    assert (lanes / "COUNT-CHANGES.tsv").read_text().count(S.LEFT_PLAN) == 1


def test_an_acked_loss_publishes(tmp_path):
    seed_required_ledgers(tmp_path)
    cache = tmp_path / "c.json"
    cache.write_text(json.dumps(CACHE))
    S.write([], cache, tmp_path, "t1")
    lanes = tmp_path / "lanes"
    cache.write_text(json.dumps(_renamed(CACHE, "a", "a_renamed")))
    (lanes / "UNIT-LEFT-ACK.tsv").write_text("KV\ta\tCOORD: plan id renamed on purpose\n")
    S.write([], cache, tmp_path, "t2")
    assert "a_renamed" in (lanes / "STAGE1-TALLY.tsv").read_text()
    cc = lanes / "COUNT-CHANGES.tsv"
    assert S.LEFT_PLAN not in (cc.read_text() if cc.exists() else "")


X, Y = "7" * 64, "8" * 64


def _left(before, rows, tmp_path):
    return [(d, u) for d, u, _ in S.units_left_plan(before, rows, tmp_path)]


def test_units_left_plan_rules_each_condition(tmp_path):
    """#156 review: the successor / counted / stage1-yes rules each decide whether a rename blocks the publish; mutants of each survived"""
    old = lambda **kw: {("KV", "a"): dict(dict(stage1="yes", signed="no", odb_sha256=X), **kw)}
    gone = [dict(die="KV", unit="other", stage1="yes", signed="no", odb_sha256=Y)]
    assert _left(old(), gone, tmp_path) == [("KV", "a")]                                                         # vanished, no successor: blocks
    succ = lambda **kw: gone + [dict(dict(die="KV", unit="a_renamed", stage1="yes", signed="no", odb_sha256=X), **kw)]
    assert _left(old(), succ(), tmp_path) == []                                                                  # same counted database under a new id: a rename, publishes
    assert _left(old(), succ(odb_sha256=Y), tmp_path) == [("KV", "a")]                                           # a successor with another sha is not a successor
    assert _left(old(), succ(stage1="no", signed="yes"), tmp_path) == [("KV", "a")]                             # the successor must itself be a STAGE-1 row
    assert _left(old(), succ(stage1="no", signed="no"), tmp_path) == [("KV", "a")]
    assert _left(old(odb_sha256=""), succ(odb_sha256=""), tmp_path) == [("KV", "a")]                             # no database to follow: no successor can be matched
    assert _left(old(stage1="no", signed="no"), gone, tmp_path) == []                                            # never counted: nothing was lost
    assert _left(old(stage1="no", signed="yes"), gone, tmp_path) == [("KV", "a")]                                # signed only still counts as counted
    assert _left(old(stage1="yes", signed="no"), gone, tmp_path) == [("KV", "a")]
    assert _left(old(), gone + [dict(die="KV", unit="a", stage1="no", signed="no", odb_sha256="")], tmp_path) == []   # the id is still in the plan
    (tmp_path / "UNIT-LEFT-ACK.tsv").write_text("KV\ta\tCOORD ack\n")
    assert _left(old(), gone, tmp_path) == []


def test_a_blocked_run_publishes_nothing_records_no_baseline_and_main_exits_nonzero(tmp_path, monkeypatch, capsys):
    """#156 review: a blocked run used to return rows (write() then recorded the ledger baseline) and main() printed the unpublished lower number and exited 0"""
    seed_required_ledgers(tmp_path)
    cache = tmp_path / "c.json"
    cache.write_text(json.dumps(CACHE))
    assert S.write([], cache, tmp_path, "t1")
    lanes = tmp_path / "lanes"
    keep = {n: (lanes / n).read_text() for n in ("STAGE1-TALLY.tsv", "PUBLISHED-COUNT.txt", "STAGE1-SUMMARY.txt")}
    floor = lanes / hub_coord.FLOOR_FILE
    base = floor.read_text() if floor.exists() else None
    cache.write_text(json.dumps(_renamed(CACHE, "a", "a_renamed")))
    assert S.write([], cache, tmp_path, "t2") == []                                                              # nothing published
    assert {n: (lanes / n).read_text() for n in keep} == keep                                                    # no published file touched
    assert (floor.read_text() if floor.exists() else None) == base                                              # no baseline recorded for a publish that did not happen
    tiers = tmp_path / "tiers.tsv"
    tiers.write_text("die\telement\n")
    monkeypatch.setenv(hub_coord.NONHUB_ENV, "1")
    assert S.main(["--tiers", str(tiers), "--coord", str(tmp_path), "--cache", str(cache)]) == 3                 # cron sees a failure
    out = capsys.readouterr()
    assert "nothing published" in out.err and "ROUTED" not in out.out                                           # and no unpublished number on stdout


def test_unit_left_ack_is_a_publish_input():
    assert "UNIT-LEFT-ACK.tsv" in S.PUBLISH_INPUTS


def test_explorer_numbers_print_the_snapshot_age_and_units_counted_since(tmp_path):
    """COUNT-AUDIT I10 (R79): a 6-day-old snapshot that lists every plan unit made '816 / 816 resolved' true by construction"""
    import os
    import time
    snap = tmp_path / "evidence/RECORDS-HYGIENE/ROUTED-EXPLORER-1210.tsv"
    snap.parent.mkdir(parents=True)
    snap.write_text("KV\told\tyes\tsigned\tsigned\tY\nKV\told2\tyes\tsigned\tsigned\tY\nKV\tnew\tno\twaiting\twaiting\tN\n")
    old = time.time() - 6 * 86400
    os.utime(snap, (old, old))
    rows = [dict(die="KV", unit="old", stage1="yes"), dict(die="KV", unit="old2", stage1="yes"), dict(die="KV", unit="new", stage1="yes")]
    x = S.explorer_split(rows, tmp_path)
    assert x["since"] == 1 and 5.9 < x["age_days"] < 6.1
    txt = S.explorer_numbers(rows, tmp_path)
    assert "listed in the explorer snapshot" in txt and "resolved on explorer" not in txt
    assert "days old" in txt and "1 counted units were not counted when it was taken" in txt


def test_a_unit_missing_from_the_snapshot_is_not_also_counted_as_counted_since(tmp_path):
    """#157 review: 'since' (in the snapshot, not counted then) and 'not in the snapshot' are disjoint; a mutant counting missing rows in both survived"""
    snap = tmp_path / "evidence/RECORDS-HYGIENE/ROUTED-EXPLORER-1210.tsv"
    snap.parent.mkdir(parents=True)
    snap.write_text("KV\told\tyes\tsigned\tsigned\tY\nKV\tnew\tno\twaiting\twaiting\tN\n")
    rows = [dict(die="KV", unit="old", stage1="yes"), dict(die="KV", unit="new", stage1="yes"), dict(die="KV", unit="not_listed", stage1="yes")]
    x = S.explorer_split(rows, tmp_path)
    assert (x["since"], x["unknown"], x["counted"]) == (1, 1, 3)
    assert "1 counted units were not counted when it was taken" in S.explorer_numbers(rows, tmp_path) and "not in the snapshot 1)" in S.explorer_numbers(rows, tmp_path)


def test_cell_pins_state_labels_a_zero_scan_by_what_it_could_see():
    """COUNT-AUDIT I13: 0 of 728 zero-short scans proved it saw cell pins; 210 had no cells; 518 cannot be told"""
    assert S.cell_pins_state(None) == "-"
    assert S.cell_pins_state({"stats": {"cell_pin_shapes": 12, "cell_insts": 5}}) == "CELL-PINS-SEEN"
    assert S.cell_pins_state({"stats": {"cell_pin_shapes": 0, "cell_insts": 0}}) == "NO-CELLS"
    assert S.cell_pins_state({"stats": {"cell_pin_shapes": 0, "cell_insts": 7}}) == "CELL-PINS-UNKNOWN"     # cells, no cell pin read: blind-suspect
    assert S.cell_pins_state({"stats": {"wired": 3}}) == "CELL-PINS-UNKNOWN"                               # field absent (old scanner)
    assert S.cell_pins_state({"stats": {"cell_pin_shapes": 0}}) == "CELL-PINS-UNKNOWN"                     # no cell count: cannot say the block has no cells


def test_evidence_scans_and_summary_carry_the_cell_pin_label(tmp_path):
    res = tmp_path / "evidence/LAYERS2/pinsweep/results"
    res.mkdir(parents=True)
    shas = {"a" * 64: {"shorts": 0, "stats": {"cell_pin_shapes": 4, "cell_insts": 2}, "scanner_version": 3},
            "b" * 64: {"shorts": 0, "stats": {"cell_pin_shapes": 0, "cell_insts": 0}},
            "c" * 64: {"shorts": 0, "stats": {"wired": 1}}}
    for k, v in shas.items():
        (res / (k + ".json")).write_text(json.dumps(v))
    rows = [dict(die="KV", unit=u, stage1="yes", basis=S.EVIDENCE, odb_sha256=k) for u, k in zip("xyz", shas)]
    text = S.evidence_scan_text(rows, tmp_path, "now").splitlines()
    assert text[1].endswith("scanner_cell_pins\tscanner_version")
    assert [ln.split("\t")[-2:] for ln in text[2:]] == [["CELL-PINS-SEEN", "3"], ["NO-CELLS", "-"], ["CELL-PINS-UNKNOWN", "-"]]
    assert "1 CELL-PINS-SEEN, 1 NO-CELLS, 1 CELL-PINS-UNKNOWN" in S.cell_pins_line(rows, tmp_path)


def test_cell_pins_line_filters_shorts_zero_stage1_yes_and_no_hbm(tmp_path):
    """#158 review: the summary line counts only counted (stage1 yes), non-HBM units whose scan read shorts == 0; three mutants survived"""
    res = tmp_path / "evidence/LAYERS2/pinsweep/results"
    res.mkdir(parents=True)
    seen = {"shorts": 0, "stats": {"cell_pin_shapes": 4, "cell_insts": 2}}
    for k, v in {"a" * 64: seen, "b" * 64: dict(seen, shorts=2), "c" * 64: seen, "d" * 64: seen}.items():
        (res / (k + ".json")).write_text(json.dumps(v))
    rows = [dict(die="KV", unit="counted", stage1="yes", odb_sha256="a" * 64), dict(die="KV", unit="has_shorts", stage1="yes", odb_sha256="b" * 64),
            dict(die="KV", unit="not_counted", stage1="no", odb_sha256="c" * 64), dict(die="HBM", unit="hbm", stage1="yes", odb_sha256="d" * 64),
            dict(die="KV", unit="no_db", stage1="yes", odb_sha256="")]
    assert "1 CELL-PINS-SEEN, 0 NO-CELLS, 0 CELL-PINS-UNKNOWN" in S.cell_pins_line(rows, tmp_path)


def test_no_cells_needs_the_cell_pin_field_too():
    """#158 review: a result of an old scanner (no cell_pin_shapes field) must not read NO-CELLS just because it has a zero cell count"""
    assert S.cell_pins_state({"stats": {"cell_insts": 0}}) == "CELL-PINS-UNKNOWN"
    assert S.cell_pins_state({"stats": {"cell_insts": 0, "cell_pin_shapes": 0}}) == "NO-CELLS"


def test_the_summary_carries_the_cell_pin_line_through_the_real_publish(tmp_path):
    """#158 review: the wiring is run, not grepped: S.write must put the line into STAGE1-SUMMARY.txt"""
    seed_required_ledgers(tmp_path)
    res = tmp_path / "lanes" / "evidence" / "LAYERS2" / "pinsweep" / "results"
    res.mkdir(parents=True)
    sha = "9" * 64
    (res / (sha + ".json")).write_text(json.dumps({"shorts": 0, "stats": {"cell_pin_shapes": 3, "cell_insts": 1}}))
    cache = tmp_path / "c.json"
    cache.write_text(json.dumps(CACHE))
    S.write([item("mod_d", src="x:/ECTLK/q3__302.4x172.8/signoff.json", odb_sha256=sha)], cache, tmp_path, "now")
    summ = (tmp_path / "lanes" / "STAGE1-SUMMARY.txt").read_text()
    assert "SHORT SCAN 0 BY CELL PINS" in summ and "1 CELL-PINS-SEEN, 0 NO-CELLS, 0 CELL-PINS-UNKNOWN" in summ


EXC_HEAD = "# unit\tlayer\treason\towner\tcounted\tdie\tdb_sha12\n"
S11, S10, S12, SU = "a1" * 32, "b2" * 32, "c3" * 32, "d4" * 32


def _old_stack_rows(tmp_path, cache):
    return by_unit(S.write([item("mod_d", src="x:/ECTLK/q3__302.4x172.8/signoff.json", odb_sha256=S11), item("core_x", odb_sha256=S10), item("b", odb_sha256=S12),
                            item("c", odb_sha256=SU)], cache, tmp_path, "now"))


def test_granted_m10_m11_exceptions_are_not_old_stack_through_the_real_publish_path(tmp_path):
    """COORD 12-18 (R81 D3): a listed M10/M11 exception carries no old-stack mark; an unlisted M10+ unit, any M12 unit and a layer above the grant stay marked.
    Real row shapes (OLD-STACK.tsv: sha, die, unit, top layer; M10-M11-EXCEPTIONS.tsv: unit, layer, reason, owner, counted, die, db_sha12)"""
    seed_required_ledgers(tmp_path)
    lanes = tmp_path / "lanes"
    (lanes / "OLD-STACK.tsv").write_text("# odb sha256\tdie\tunit\ttop signal layer\n" + "".join("%s\tKV\t%s\t%s\n" % (sha, u, lay) for sha, u, lay in (
        (S11, "mod_d", "M11"), (S10, "core_x", "M10"), (S12, "b", "M12"), (SU, "c", "M11"))))
    (lanes / "M10-M11-EXCEPTIONS.tsv").write_text(
        EXC_HEAD
        + "mod_d\tM11\tstack13 M11 comparison kit\tKV-DSDV\tcounted at stage 1 (cited db)\tkv\t%s\n" % S11[:12]                      # listed, sha matches
        + "core_x\tM10\tdata net on M10: physical fix tried and failed\tKV\tcounted (baseline route)\tKV\t-\n"                       # listed, no sha: matches by unit + die
        + "b\tM12\tsignal metal above M9 on the superseded 13-layer-stack plan\tKV\tcounted at stage 1 (cited db)\tKV\t%s\n" % S12[:12]   # M12 is never excepted
        + "c\tM10\tgranted at M10 only\tKV\tcounted\tKV\t%s\n" % SU[:12])                                            # unit listed at M10, the database is at M11: above the grant
    cache = tmp_path / "c.json"
    cache.write_text(json.dumps(CACHE))
    rows = _old_stack_rows(tmp_path, cache)
    assert [rows[u]["old_stack"] for u in ("d", "core_x", "b", "c")] == ["", "", "yes", "yes"]
    assert all(rows[u]["stage1"] == "yes" for u in ("d", "core_x", "b", "c"))                                       # a mark, no count change
    assert "reroute pending; counted below, shown apart): stage 1 2," in (lanes / "STAGE1-SUMMARY.txt").read_text()
    (lanes / "M10-M11-EXCEPTIONS.tsv").write_text(EXC_HEAD)                                                          # nothing granted: all four are marked again
    assert [_old_stack_rows(tmp_path, cache)[u]["old_stack"] for u in ("d", "core_x", "b", "c")] == ["yes"] * 4


def test_the_net_line_subtracts_old_stack_units_but_not_granted_exceptions(tmp_path):
    """#259 review (surviving mutant): the NET line shares the one old-stack reader; a granted M10/M11 exception stays in 'stage 1 that stands'.
    Also pins the intended rule for rows that owe no reroute: an OLD-STACK row below M10 or with an unparseable layer is not old stack"""
    sha = lambda c: c * 64
    rows = [dict(die="KV", unit=u, stage1="yes", basis="EVIDENCE", odb_sha256=sha(c)) for u, c in (("exc", "1"), ("m12", "2"), ("m9", "3"), ("dash", "4"))]
    (tmp_path / "OLD-STACK.tsv").write_text("# h\n%s\tKV\texc\tM11\n%s\tKV\tm12\tM12\n%s\tKV\tm9\tM9\n%s\tKV\tdash\t-\n" % (sha("1"), sha("2"), sha("3"), sha("4")))
    assert S.net_line(rows, tmp_path).startswith("NET stage 1 (active four): 2 = 4 - 2 old-stack - 0 signed-flag-only unverified")        # exc (no grant yet) and m12; m9 and the unparseable layer owe no reroute
    (tmp_path / "M10-M11-EXCEPTIONS.tsv").write_text(EXC_HEAD + "exc\tM11\tr\to\tcounted\tKV\t%s\n" % sha("1")[:12])
    assert S.net_line(rows, tmp_path).startswith("NET stage 1 (active four): 3 = 4 - 1 old-stack")                                       # the grant takes exc out
    (tmp_path / "OLD-STACK.tsv").write_text("# h\n%s\tKV\texc\tM11\n%s\tKV\tm12\tM12\n" % (sha("1"), sha("2")))
    (tmp_path / "M10-M11-EXCEPTIONS.tsv").write_text(EXC_HEAD)
    assert S.net_line(rows, tmp_path).startswith("NET stage 1 (active four): 2 = 4 - 2 old-stack")                                   # no grant: exc counts as old stack again


def test_per_day_lines_take_the_last_row_of_each_day_and_the_newest_seven_days(tmp_path):
    """COORD 12-18 (R81): stage 1 per day and HEAD+QC DRC proven per day, from the series files"""
    ser = tmp_path / "STAGE1-SERIES.tsv"
    days = ["2026-12-%02d" % d for d in range(8, 18)]                                    # ten days: only the newest seven are printed
    ser.write_text("# h\n" + "".join("%s 10:05\t%d\t10\t20\t30\t0\t0\t0\t0\t0\t0\t0\t0\n%s 23:05\t%d\t10\t20\t30\t0\t0\t0\t0\t0\t0\t0\t0\n" % (d, 100 + i, d, 101 + i)
                                      for i, d in enumerate(days)))
    (tmp_path / S.DRC_SERIES).write_text("# h\n2026-12-16 10:05\t11\t40\t51\n2026-12-16 23:05\t11\t42\t53\n2026-12-17 23:05\t12\t45\t57\n")
    txt = S.per_day_lines(tmp_path)
    s1, drc = txt.splitlines()
    assert s1.startswith("STAGE 1 PER DAY") and s1.endswith("12-11 164, 12-12 165 (+1), 12-13 166 (+1), 12-14 167 (+1), 12-15 168 (+1), 12-16 169 (+1), 12-17 170 (+1)")
    assert "12-08" not in s1 and "12-10" not in s1                                       # the last row of a day, newest 7 days only: 12-11 .. 12-17
    assert drc.startswith("HEAD+QC DRC PROVEN PER DAY") and "series starts 2026-12-16 10:05" in drc and drc.endswith("12-16 53, 12-17 57 (+4)")
    empty = S.per_day_lines(tmp_path / "nowhere")
    assert "no data" in empty and "at the next publish" in empty


def test_drc_proven_line_counts_signed_proven_head_and_qc_only():
    import tally_marks as TM
    sha = lambda c: c * 64
    TM._SWEEP.clear()
    TM._SWEEP.update({sha("a"): 0, sha("b"): 0, sha("c"): 0, sha("d"): 3, sha("e"): 0})
    base = dict(stage1="yes", signed="yes", die_obligation="", drc_router="0.0")
    rows = [dict(base, die="HEAD", unit="h1", odb_sha256=sha("a")), dict(base, die="QC", unit="q1", odb_sha256=sha("b")), dict(base, die="QC", unit="q2", odb_sha256=sha("c")),
            dict(base, die="KV", unit="k1", odb_sha256=sha("a")),                                  # proven but not HEAD/QC
            dict(base, die="QC", unit="q3", odb_sha256=sha("d")),                                  # real markers: fail
            dict(base, die="QC", unit="q4", odb_sha256=sha("f")),                                  # not swept: unknown
            dict(base, die="HEAD", unit="h2", odb_sha256=sha("e"), signed="no"),                   # not signed
            dict(base, die="HEAD", unit="h4", odb_sha256=sha("b"), signed="no"),
            dict(base, die="HEAD", unit="h3", odb_sha256=sha("e"), stage1="no")]                   # not counted
    try:
        assert S.drc_proven_line(rows, "T") == "T\t1\t2\t3"
        # Q20: use every counted unit in the denominator, even unsigned h2 and h4.
        text = S.published_text(rows, "t", "r", {}, "s")
        assert text.splitlines()[2].startswith(
            "HEADLINE (use this one): HEAD+QC sign-off, timing + DRC proven: 3 of 7 counted units "
            "(HEAD 1 of 3, QC 2 of 4); signed as counted 7 / routed 8 (")
    finally:
        TM._SWEEP.clear()


def test_the_publish_appends_the_drc_series_and_prints_both_lines(tmp_path):
    seed_required_ledgers(tmp_path)
    cache = tmp_path / "c.json"
    cache.write_text(json.dumps(CACHE))
    S.write([item("mod_d", src="x:/ECTLK/q3__302.4x172.8/signoff.json")], cache, tmp_path, "2026-12-18 09:05")
    lanes = tmp_path / "lanes"
    assert (lanes / S.DRC_SERIES).read_text().splitlines()[1].startswith("2026-12-18 09:05\t0\t0\t0")
    for f in ("PUBLISHED-COUNT.txt", "STAGE1-SUMMARY.txt"):
        t = (lanes / f).read_text()
        assert "STAGE 1 PER DAY" in t and "HEAD+QC DRC PROVEN PER DAY" in t and "12-18" in t
    assert (lanes / "STAGE1-SUMMARY.txt").read_text().splitlines()[0].startswith("NET stage 1")                     # line 1 stays the NET line


T1, T2, T3 = "7a" * 32, "7b" * 32, "7c" * 32
TRIM_HEAD = "die\tunit\todb_sha256\tmarkers_before\tmarkers_after\tnew_m5_spacing\tmeasured_by\n"


def test_trim_spacing_mark_through_the_real_publish_path_loses_proven_and_clean_but_no_count(tmp_path):
    """COORD 12-18 (KV-PV-STRAP): KV records trimmed by pg_strap_trim show new M5 spacing markers the router's count (5_2_route.json) hides.  Mark only: routed
    and signed stay, the unit loses DRC-proven and clean-routed until the halo rebuild replaces the database (a new sha clears the mark)"""
    import tally_marks as TM
    seed_required_ledgers(tmp_path)
    (tmp_path / "lanes" / "evidence").mkdir(exist_ok=True)
    cache = tmp_path / "c.json"
    cache.write_text(json.dumps(CACHE))
    items = [item("mod_d", src="x:/ECTLK/q3__302.4x172.8/signoff.json", odb_sha256=T1, drc_router="0.0"), item("core_x", odb_sha256=T2, drc_router="0.0")]
    base = by_unit(S.write(items, cache, tmp_path, "now"))
    sweep = {T1: 0, T2: 0}
    (tmp_path / "lanes" / "evidence" / "KV-TRIM-SPACING.tsv").write_text(
        TRIM_HEAD + "KV\tmod_d\t%s\t2562\t2562\t23\tKV-PV-STRAP drt::check_drc 12-18\n" % T1                     # marks
        + "KV\tcore_x\t%s\t10\t10\t0\tKV-PV-STRAP\n" % T2                                                          # zero new markers: no mark
        + "KV\tother\t%s\t1\t2\t5\t\n" % T3)                                                                       # no measured_by: malformed
    after = by_unit(S.write(items, cache, tmp_path, "now"))
    assert base["d"]["trim_spacing"] == "" and after["d"]["trim_spacing"].startswith("post-route strap trim: 23 new M5 Metal Spacing marker(s)")
    assert after["core_x"]["trim_spacing"] == ""
    assert [(after[u]["stage1"], after[u]["signed"]) for u in ("d", "core_x")] == [(base[u]["stage1"], base[u]["signed"]) for u in ("d", "core_x")]    # no count change
    assert ("trim-spacing", after["d"]["trim_spacing"]) in TM.mark_classes(after["d"]) and TM.class_fix("trim-spacing") != TM.UNCLASSIFIED
    TM._SWEEP.clear()
    TM._SWEEP.update(sweep)
    try:
        assert TM.drc_state(base["d"]) in ("proven", "unknown") and TM.drc_state(after["d"]) == "unknown"            # a marked unit is never DRC-proven
        assert TM.drc_state(dict(after["d"], trim_spacing="")) != "fail"
    finally:
        TM._SWEEP.clear()
    assert TM.is_marked(after["d"]) and not TM.is_marked(dict(after["d"], trim_spacing=""))                       # it loses clean-routed
    assert "trim-spacing" in (tmp_path / "lanes" / "MARKS-TO-CLEAR.tsv").read_text()


def test_trim_spacing_rows_are_sha_bound_and_malformed_rows_logged(tmp_path, capsys):
    import tally_marks as TM
    (tmp_path / "evidence").mkdir()
    (tmp_path / "evidence" / "KV-TRIM-SPACING.tsv").write_text(
        TRIM_HEAD + "KV\ta\t%s\t1\t2\t3\tm\n" % T1 + "KV\tb\t%s\t1\t2\t3\tm\n" % T1.upper() + "KV\tc\t%s\t1\t2\tx\tm\n" % T2 + "KV\td\t%s\t1\t2\t-1\tm\n" % T2
        + "KV\te\t%s\tx\t2\t3\tm\n" % T2 + "KV\tf\t%s\t1\t2\t3\t \n" % T3 + "KV\tg\t%s\t1\tx\t3\tm\n" % T2 + "KV\tshort\n")
    got = TM.trim_spacing_read(tmp_path)
    assert list(got) == [T1] and "7 malformed row(s) skipped" in capsys.readouterr().err       # incl. a non-numeric markers_after (review gap)
    assert TM.trim_spacing_read(tmp_path / "nowhere") == {}


def test_non_ascii_or_oddly_formed_integers_are_malformed_rows_and_never_abort_the_publish(tmp_path, capsys):
    """#269 review HIGH: '\u00b2' passes str.isdigit() but int() raises ValueError, which escaped the reader and aborted the WHOLE publish"""
    import tally_marks as TM
    (tmp_path / "evidence").mkdir()
    shapes = ["\u00b2", "\u0661\u0662", "1_0", " 5", "+5", "5.0", "", "\uff15", "-5", "0x5", "5e1"]
    lines = []
    for field in (3, 4, 5):
        for bad in shapes:
            cols = ["1", "2", "3"]
            cols[field - 3] = bad
            lines.append("KV\tu\t%s\t%s\tm\n" % (T1, "\t".join(cols)))
    (tmp_path / "evidence" / "KV-TRIM-SPACING.tsv").write_text(TRIM_HEAD + "".join(lines))
    assert TM.trim_spacing_read(tmp_path) == {}                                                       # no exception, no mark
    assert "%d malformed row(s) skipped" % len(lines) in capsys.readouterr().err
    (tmp_path / "evidence" / "KV-TRIM-SPACING.tsv").write_text(TRIM_HEAD + "KV\tu\t%s\t12\t35\t23\tm\n" % T1)
    assert "23 new M5 Metal Spacing marker(s)" in TM.trim_spacing_read(tmp_path)[T1] and "markers 12 -> 35" in TM.trim_spacing_read(tmp_path)[T1]


def test_a_zero_marker_remeasure_of_the_same_sha_clears_the_mark_and_the_latest_row_wins(tmp_path, capsys):
    import tally_marks as TM
    (tmp_path / "evidence").mkdir()
    f = tmp_path / "evidence" / "KV-TRIM-SPACING.tsv"
    f.write_text(TRIM_HEAD + "KV\tu\t%s\t5\t8\t3\tfirst\n" % T1 + "KV\tu\t%s\t8\t8\t0\tre-measure\n" % T1)
    assert TM.trim_spacing_read(tmp_path) == {} and capsys.readouterr().err == ""                    # a valid zero row is not malformed
    f.write_text(TRIM_HEAD + "KV\tu\t%s\t8\t8\t0\tfirst\n" % T1 + "KV\tu\t%s\t8\t11\t3\tlater\n" % T1)
    assert "3 new M5" in TM.trim_spacing_read(tmp_path)[T1]                                        # and a later marking row re-marks
    f.write_text(TRIM_HEAD + "KV\tu\t%s\t5\t8\t3\tx\n" % T1 + "KV\tother\t%s\t8\t8\t0\ty\n" % T2)
    assert list(TM.trim_spacing_read(tmp_path)) == [T1]                                           # a zero row of ANOTHER sha clears nothing


def test_a_trim_spacing_mark_takes_a_proven_unit_back_to_unknown():
    import tally_marks as TM
    sha = "a" * 64
    row = dict(stage1="yes", signed="yes", die="KV", unit="u", die_obligation="", drc_router="0.0", odb_sha256=sha)
    TM._SWEEP.clear()
    TM._SWEEP[sha] = 0
    try:
        assert TM.drc_state(row) == "proven" and TM.drc_state(dict(row, trim_spacing="post-route strap trim: 23 new")) == "unknown"
        TM._SWEEP[sha] = 4
        assert TM.drc_state(dict(row, trim_spacing="x")) == "fail"                      # a real marker still outranks the trim mark
    finally:
        TM._SWEEP.clear()


def _trim_file(tmp_path, *rows):
    (tmp_path / "evidence").mkdir(exist_ok=True)
    (tmp_path / "evidence" / "KV-TRIM-SPACING.tsv").write_text(TRIM_HEAD + "".join(r + "\n" for r in rows))


def test_the_last_of_two_marking_rows_of_one_sha_wins(tmp_path):
    """#269 follow-up (the surviving mutant): two marking rows with different counts: the LAST row is the measurement"""
    import tally_marks as TM
    _trim_file(tmp_path, "KV\tu\t%s\t5\t8\t3\tfirst" % T1, "KV\tu\t%s\t8\t13\t5\tsecond" % T1)
    assert "5 new M5" in TM.trim_spacing_read(tmp_path)[T1] and "second" in TM.trim_spacing_read(tmp_path)[T1] and "3 new" not in TM.trim_spacing_read(tmp_path)[T1]


def test_a_zero_row_must_not_have_gained_markers_and_measured_by_is_required(tmp_path, capsys):
    """#269 follow-up: a zero-new-marker row with markers_after > markers_before is contradictory: malformed, the earlier mark stays"""
    import tally_marks as TM
    _trim_file(tmp_path, "KV\tu\t%s\t5\t8\t3\tfirst" % T1, "KV\tu\t%s\t2562\t2600\t0\tcontradictory" % T1)
    assert T1 in TM.trim_spacing_read(tmp_path) and "1 malformed row(s) skipped" in capsys.readouterr().err
    _trim_file(tmp_path, "KV\tu\t%s\t5\t8\t3\tfirst" % T1, "KV\tu\t%s\t8\t8\t0\t " % T1)                      # a zero row needs measured_by like every row
    assert T1 in TM.trim_spacing_read(tmp_path) and "1 malformed row(s) skipped" in capsys.readouterr().err
    _trim_file(tmp_path, "KV\tu\t%s\t5\t8\t3\tfirst" % T1, "KV\tu\t%s\t8\t8\t0\tok" % T1)                       # equal counts: a valid re-measure clears
    assert TM.trim_spacing_read(tmp_path) == {}
    _trim_file(tmp_path, "KV\tu\t%s\t5\t8\t3\tfirst" % T1, "KV\tu\t%s\t8\t7\t0\tok" % T1)                       # fewer markers after: clears
    assert TM.trim_spacing_read(tmp_path) == {}


def test_measured_at_orders_rows_when_both_carry_it(tmp_path, capsys):
    import tally_marks as TM
    a, b = "2026-12-18T09:05:00Z", "2026-12-18T10:05:00Z"
    _trim_file(tmp_path, "KV\tu\t%s\t5\t8\t3\tlater\t%s" % (T1, b), "KV\tu\t%s\t5\t9\t4\tolder-appended-after\t%s" % (T1, a))
    assert "3 new" in TM.trim_spacing_read(tmp_path)[T1]                                                       # the older measurement appended later does not override
    _trim_file(tmp_path, "KV\tu\t%s\t5\t8\t3\tfirst\t%s" % (T1, a), "KV\tu\t%s\t5\t9\t4\tsecond\t%s" % (T1, b))
    assert "4 new" in TM.trim_spacing_read(tmp_path)[T1]
    _trim_file(tmp_path, "KV\tu\t%s\t5\t8\t3\tlater\t%s" % (T1, b), "KV\tu\t%s\t8\t8\t0\told-zero\t%s" % (T1, a))
    assert T1 in TM.trim_spacing_read(tmp_path)                                                                # an older zero row does not clear a newer mark
    _trim_file(tmp_path, "KV\tu\t%s\t5\t8\t3\tno-time" % T1, "KV\tu\t%s\t5\t9\t4\twith-time\t%s" % (T1, a))
    assert "4 new" in TM.trim_spacing_read(tmp_path)[T1]                                                       # only one carries it: file order
    capsys.readouterr()
    for bad_at in ("2026-12-18 09:05:00Z", "2026-12-18T09:05Z", "2026-12-18T09:05:00+01:00", "yesterday", "２０２６-12-18T09:05:00Z"):
        _trim_file(tmp_path, "KV\tu\t%s\t5\t8\t3\tm\t%s" % (T1, bad_at))
        assert TM.trim_spacing_read(tmp_path) == {} and "1 malformed row(s) skipped" in capsys.readouterr().err, bad_at


NOW = 1797584700.0                                                  # 2026-12-18T09:05:00Z, a fixed clock for the measured_at bounds


def test_measured_at_must_be_a_real_time_not_in_the_future_and_upper_case_z(tmp_path, capsys):
    """#271 review: a future-dated row (a zero row above all) outranks every later real measurement forever; an impossible date passes a shape check"""
    import tally_marks as TM
    for bad_at in ("2026-13-45T99:99:99Z", "2026-02-30T10:00:00Z", "2026-12-18T24:00:00Z", "9999-12-31T23:59:59Z", "2026-12-18T09:10:01Z",     # impossible, impossible, impossible, far future, now + 5 min + 1 s
                   "2026-12-18T09:05:00z", "2026-12-18t09:05:00Z"):                                                                       # lower-case z / t
        _trim_file(tmp_path, "KV\tu\t%s\t5\t8\t3\tm\t%s" % (T1, bad_at))
        assert TM.trim_spacing_read(tmp_path, now=NOW) == {} and "1 malformed row(s) skipped" in capsys.readouterr().err, bad_at
    for ok_at in ("2026-12-18T09:10:00Z", "2026-12-18T09:05:00Z", "2026-12-17T00:00:00Z"):                                                  # now + 5 min exactly, now, yesterday
        _trim_file(tmp_path, "KV\tu\t%s\t5\t8\t3\tm\t%s" % (T1, ok_at))
        assert T1 in TM.trim_spacing_read(tmp_path, now=NOW), ok_at
    _trim_file(tmp_path, "KV\tu\t%s\t5\t8\t3\tm\t2026-12-18T09:00:00Z" % T1, "KV\tu\t%s\t8\t8\t0\tzero\t9999-12-31T23:59:59Z" % T1)
    assert T1 in TM.trim_spacing_read(tmp_path, now=NOW)                                                                                      # the future zero row cannot suppress the mark


def test_equal_timestamps_tie_to_the_later_file_row_and_mixed_rows_are_refused(tmp_path, capsys):
    import tally_marks as TM
    a, b = "2026-12-18T09:00:00Z", "2026-12-18T09:01:00Z"
    _trim_file(tmp_path, "KV\tu\t%s\t5\t8\t3\tfirst\t%s" % (T1, a), "KV\tu\t%s\t5\t9\t4\tsecond\t%s" % (T1, a))
    assert "4 new" in TM.trim_spacing_read(tmp_path, now=NOW)[T1]                                                                              # equal times: the later file row
    capsys.readouterr()
    _trim_file(tmp_path, "KV\tu\t%s\t5\t8\t3\tstamped\t%s" % (T1, a), "KV\tu\t%s\t5\t9\t4\tunstamped-later" % T1)
    got = TM.trim_spacing_read(tmp_path, now=NOW)
    assert "3 new" in got[T1] and "1 malformed row(s) skipped" in capsys.readouterr().err                                                      # an unstamped row cannot override a stamped one
    _trim_file(tmp_path, "KV\tu\t%s\t5\t8\t3\tunstamped" % T1, "KV\tu\t%s\t5\t9\t4\tstamped-later\t%s" % (T1, b), "KV\tu\t%s\t5\t9\t6\tolder\t%s" % (T1, a))
    assert "4 new" in TM.trim_spacing_read(tmp_path, now=NOW)[T1]                                                                              # stamped after unstamped: ordered by time from then on
    _trim_file(tmp_path, "KV\tu\t%s\t5\t8\t3\tx\t%s" % (T1, a), "KV\tv\t%s\t5\t9\t4\tother-sha-unstamped" % T2)
    assert set(TM.trim_spacing_read(tmp_path, now=NOW)) == {T1, T2}                                                                            # mixing is per sha, not per file


def test_seconds_61_are_refused_and_60_allowed_and_a_skewed_row_turns_valid_when_the_clock_passes_it(tmp_path, capsys):
    """#273 follow-up: strptime accepts :61, a leap second is :60 at most; the documented retroactivity of a row stamped ahead of the publish clock"""
    import tally_marks as TM
    _trim_file(tmp_path, "KV\tu\t%s\t5\t8\t3\tm\t2026-12-18T09:04:61Z" % T1)
    assert TM.trim_spacing_read(tmp_path, now=NOW) == {} and "1 malformed row(s) skipped" in capsys.readouterr().err
    _trim_file(tmp_path, "KV\tu\t%s\t5\t8\t3\tm\t2026-12-18T09:04:60Z" % T1)
    assert T1 in TM.trim_spacing_read(tmp_path, now=NOW)
    # retroactivity: a zero row stamped 20 minutes ahead is refused now, becomes valid once the publish clock passes it and then outranks the row appended after it
    _trim_file(tmp_path, "KV\tu\t%s\t5\t8\t3\tfirst\t2026-12-18T09:00:00Z" % T1, "KV\tu\t%s\t8\t8\t0\tfast-host\t2026-12-18T09:25:00Z" % T1,
               "KV\tu\t%s\t8\t12\t4\tlater\t2026-12-18T09:10:00Z" % T1)
    assert "4 new" in TM.trim_spacing_read(tmp_path, now=NOW)[T1]
    assert T1 not in TM.trim_spacing_read(tmp_path, now=NOW + 1800)


def _swaps(lanes):
    cc = lanes / "COUNT-CHANGES.tsv"
    return [ln for ln in (cc.read_text().splitlines() if cc.exists() else []) if S.SWAP_TEXT in ln]


def test_a_counted_database_swap_is_logged_once_and_changes_no_count(tmp_path):
    """COORD R82 P9/N1 + review of #290: logged when the counted DATABASE changes; once, even when later steps of the publish fail and it is retried"""
    seed_required_ledgers(tmp_path)
    cache = tmp_path / "c.json"
    cache.write_text(json.dumps(CACHE))
    r1, r2 = "1" * 64, "2" * 64
    lanes = tmp_path / "lanes"
    S.write([item("a", record=r1, odb_sha256=X)], cache, tmp_path, "t1")
    S.write([item("a", record=r1, odb_sha256=X)], cache, tmp_path, "t2")                       # same database: no row
    assert _swaps(lanes) == []
    real_put, calls = S._put, []

    def failing(path, text):                                                                     # fails AFTER the change rows were appended, before .tally.last moves
        if Path(path).name == "STAGE1-TALLY.tsv":
            calls.append(1)
            raise OSError("injected")
        return real_put(path, text)
    S._put = failing
    try:
        for t in ("f1", "f2"):
            try:
                S.write([item("a", record=r2, odb_sha256=Y)], cache, tmp_path, t)
            except OSError:
                pass
    finally:
        S._put = real_put
    assert len(calls) == 2 and len(_swaps(lanes)) == 1                                           # two injected failures: one row
    rows = S.write([item("a", record=r2, odb_sha256=Y)], cache, tmp_path, "t3")
    a = by_unit(rows)["a"]
    assert (a["stage1"], a["signed"]) == ("yes", "yes")
    sw = _swaps(lanes)
    assert len(sw) == 1 and "\ta\t" in sw[0] and "database %s -> %s" % (X[:12], Y[:12]) in sw[0] and "count unchanged" in sw[0]
    assert "stage1 yes signed yes\tstage1 yes signed yes" in sw[0]
    S.write([item("a", record=r2, odb_sha256=Y)], cache, tmp_path, "t4")
    assert len(_swaps(lanes)) == 1
    S.write([item("a", record=r1, odb_sha256=X)], cache, tmp_path, "t5")                       # back again is a new swap
    S.write([item("a", record=r2, odb_sha256=Y)], cache, tmp_path, "t6")                       # and forward again too
    assert len(_swaps(lanes)) == 3


def test_a_record_only_change_is_not_logged(tmp_path):
    """review of #290 (B): alias donors copy the representative's record onto every member: same database, other record id, no row"""
    seed_required_ledgers(tmp_path)
    cache = tmp_path / "c.json"
    cache.write_text(json.dumps(CACHE))
    S.write([item("a", record="1" * 64, odb_sha256=X)], cache, tmp_path, "t1")
    S.write([item("a", record="2" * 64, odb_sha256=X)], cache, tmp_path, "t2")
    assert _swaps(tmp_path / "lanes") == []


def test_only_counted_units_log_a_swap_and_the_after_column_is_the_new_credit(tmp_path):
    """review of #290 (E): a unit that is not counted before or after stays silent; 'signed no' is carried into both columns"""
    before = {("KV", "u"): dict(stage1="yes", signed="no", odb_sha256=X, record="r"), ("KV", "v"): dict(stage1="no", signed="no", odb_sha256=X, record="r")}
    rows = [dict(die="KV", unit="u", stage1="yes", signed="no", odb_sha256=Y, record="r"),
            dict(die="KV", unit="v", stage1="no", signed="no", odb_sha256=Y, record="r")]
    out = S.change_rows(before, rows, tmp_path, "now")
    assert len(out) == 1 and out[0].split("\t")[1:5] == ["KV", "u", "stage1 yes signed no", "stage1 yes signed no"]
    rows[0]["signed"] = "yes"                                                                    # a credit change takes the ordinary path, not the swap row
    assert S.SWAP_TEXT not in S.change_rows(before, rows, tmp_path, "now")[0]
    rows[0].update(signed="no", odb_sha256="")                                                   # no database to compare: silent
    assert S.change_rows(before, rows, tmp_path, "now") == []


def test_a_missing_or_corrupt_baseline_is_loud_and_never_stops_the_publish(tmp_path, capsys):
    """review of #290 (C): no readable baseline silently switched off the change rows and the left-the-plan guard"""
    seed_required_ledgers(tmp_path)
    cache = tmp_path / "c.json"
    cache.write_text(json.dumps(CACHE))
    lanes = tmp_path / "lanes"
    rows = S.write([item("a", record="1" * 64, odb_sha256=X)], cache, tmp_path, "t1")           # first publish: nothing to compare with
    err = capsys.readouterr().err
    assert rows and "ADVISORY no baseline tally" in err
    assert "ADVISORY no baseline tally" in (lanes / "PUBLISHED-COUNT.txt").read_text()
    rows = S.write([item("a", record="1" * 64, odb_sha256=X)], cache, tmp_path, "t2")           # healthy baseline: silent
    assert "ADVISORY" not in capsys.readouterr().err and "ADVISORY" not in (lanes / "PUBLISHED-COUNT.txt").read_text()
    (lanes / ".tally.last").write_text("garbage\x00\n")
    rows = S.write([item("a", record="1" * 64, odb_sha256=X)], cache, tmp_path, "t3")
    err = capsys.readouterr().err
    assert rows and ".tally.last has no tally rows" in err and "read STAGE1-TALLY.tsv instead" in err and ".tally.last has no tally rows" in (lanes / "PUBLISHED-COUNT.txt").read_text()
    (lanes / ".tally.last").write_text("")
    (lanes / "STAGE1-TALLY.tsv").write_text("")
    assert S.write([item("a", record="1" * 64, odb_sha256=X)], cache, tmp_path, "t4")
    assert "no baseline tally (.tally.last has no tally rows; STAGE1-TALLY.tsv has no tally rows)" in capsys.readouterr().err


def _two(tmp_path, cands, allow=None, first=None):
    """publish unit KV a: first with its counted record (r1/X), then with `cands` (a list of (record, db, generated)) through the real publish path"""
    import swap_allowed
    lanes = seed_required_ledgers(tmp_path)
    cache = tmp_path / "c.json"
    cache.write_text(json.dumps(CACHE))
    S.write([item("a", record="1" * 64, odb_sha256=X, generated="1")], cache, tmp_path, "t1")
    for rec, db, gen in (first or ()):
        pass
    if allow is not None:
        (lanes / "SWAP-ALLOWED.tsv").write_text(allow)
    items = [item("a", record="1" * 64, odb_sha256=X, generated="1")] + [item("a", record=r, odb_sha256=d, generated=g) for r, d, g in cands]
    rows = S.write(items, cache, tmp_path, "t2")
    return by_unit(rows)["a"], lanes


def test_a_waiting_candidate_does_not_replace_the_counted_record(tmp_path, capsys):
    """COORD R83 (3): a newer record for a counted unit is only a candidate; it waits (loudly) until SWAP-ALLOWED.tsv names it"""
    r2 = "2" * 64
    capsys.readouterr()
    a, lanes = _two(tmp_path, [(r2, Y, "2")])
    err = capsys.readouterr().err
    assert (a["record"], a["odb_sha256"], a["stage1"]) == ("1" * 64, X, "yes")                  # the counted record stays
    assert "candidate waiting: KV a counted record %s" % ("1" * 12) in err and "CANDIDATE WAITING: 1 counted unit(s)" in err
    assert "CANDIDATE WAITING" in (lanes / "PUBLISHED-COUNT.txt").read_text()
    cc = lanes / "COUNT-CHANGES.tsv"
    assert S.SWAP_TEXT not in (cc.read_text() if cc.exists() else "")                          # nothing swapped, nothing logged


def test_a_swap_allowed_row_lets_the_named_record_in(tmp_path, capsys):
    import swap_allowed
    r2 = "2" * 64
    gate = "96 nm gate: 0 new markers vs counted, lanes/evidence/KV-TRIM-GATE.tsv"
    row = "KV\ta\t%s\t%s\n" % (r2, gate)
    a, lanes = _two(tmp_path, [(r2, Y, "2")], allow=row)
    assert (a["record"], a["odb_sha256"]) == (r2, Y)                                            # named: it replaces the counted record
    assert S.SWAP_TEXT + "database %s -> %s" % (X[:12], Y[:12]) in (lanes / "COUNT-CHANGES.tsv").read_text()
    assert "CANDIDATE WAITING" not in (lanes / "PUBLISHED-COUNT.txt").read_text()
    # a row that names another record, or is malformed (short record, no gate text), is no permission
    for allow in ("KV\ta\t%s\t%s\n" % ("3" * 64, gate), "KV\ta\t%s\t%s\n" % (r2[:12], gate), "KV\ta\t%s\t\n" % r2, "QC\ta\t%s\t%s\n" % (r2, gate)):
        a, _ = _two(tmp_path / ("n%d" % hash(allow)), [(r2, Y, "2")], allow=allow)
        assert a["record"] == "1" * 64, allow
    for allow in ("KV\ta\t%s\t%s\n" % (r2[:12], gate), "KV\ta\t%s\t\n" % r2):                  # malformed rows are reported and are no permission
        (tmp_path / "m").mkdir(exist_ok=True)
        (tmp_path / "m" / "SWAP-ALLOWED.tsv").write_text(allow)
        assert swap_allowed.read(tmp_path / "m") == (set(), ["SWAP-ALLOWED.tsv:1"])
    # the guarded writer: validates, one row per (die, unit, record), append only
    d = tmp_path / "w"
    assert swap_allowed.append(d, "KV", "a", r2, gate, coord=_ev(tmp_path))[0].startswith("KV\ta\t" + r2)
    import pytest
    for bad in (("KV", "a", r2, gate), ("KV", "a", "x" * 64, gate), ("KV", "a", "4" * 64, "  "), ("", "a", "4" * 64, gate)):
        with pytest.raises(ValueError):
            swap_allowed.append(d, *bad, coord=_ev(tmp_path))
    assert swap_allowed.read(d)[0] == {("KV", "a", r2)}


def fit_rows(*pairs, verdict="FITS"):
    """a lanes/DIE-FIT.tsv with one row per (unit, db sha256), die KV"""
    return "# seeded\n" + "".join("KV\t%s\tyes\tno\t%s\t%s\t0\t0\t0\n" % (u, db[:12], verdict) for u, db in pairs)


def _pin_run(tmp_path, pin_db, capsys, fit=True, verdict="FITS"):
    """publish KV a counted on r1/X, then with a candidate r2/Y newer; DIE-BOUND pins the unit to `pin_db`"""
    lanes = seed_required_ledgers(tmp_path)
    cache = tmp_path / "c.json"
    cache.write_text(json.dumps(CACHE))
    S.write([item("a", record="1" * 64, odb_sha256=X, generated="1")], cache, tmp_path, "t1")
    (lanes / "DIE-BOUND.tsv").write_text("# seeded\nKV\ta\t%s\tCOORD R83 pin (test)\n" % pin_db)
    if fit:
        (lanes / "DIE-FIT.tsv").write_text(fit_rows(("a", pin_db), verdict=verdict))
    capsys.readouterr()
    rows = S.write([item("a", record="1" * 64, odb_sha256=X, generated="1"), item("a", record="2" * 64, odb_sha256=Y, generated="2")], cache, tmp_path, "t2")
    return by_unit(rows)["a"], lanes, capsys.readouterr().err


def test_a_die_bound_pin_to_another_database_is_the_authorisation_and_says_so(tmp_path, capsys):
    """review of #310 F1: a DIE-BOUND row is itself an explicit, guarded COORD ledger row: the unit moves to the pinned database, loudly, with no SWAP-ALLOWED row"""
    a, lanes, err = _pin_run(tmp_path, Y, capsys)
    assert (a["record"], a["odb_sha256"]) == ("2" * 64, Y)
    assert "SWAP VIA DIE-BOUND PIN: unit KV a counted record %s -> %s" % ("1" * 12, "2" * 12) in err
    assert "; SWAP VIA DIE-BOUND PIN" in (lanes / "COUNT-CHANGES.tsv").read_text()
    assert "SWAP VIA DIE-BOUND PIN: 1 unit(s)" in (lanes / "PUBLISHED-COUNT.txt").read_text()
    assert "CANDIDATE WAITING" not in err


@pytest.mark.parametrize("how", ["no file", "not FITS"])
def test_a_die_bound_pin_without_a_die_fit_row_does_not_swap_and_the_candidate_waits(tmp_path, capsys, how):
    """R86 P28 (COUNT-AUDIT): the pin authorises the move only for a database lanes/DIE-FIT.tsv says FITS this die's plan: otherwise the counted record is kept and the
    candidate is reported in CANDIDATES-WAITING (a pin cannot move a unit onto a database that does not fit its die)"""
    if how == "not FITS":
        a, lanes, err = _pin_run(tmp_path, Y, capsys, verdict="MISMATCH")
    else:
        a, lanes, err = _pin_run(tmp_path, Y, capsys, fit=False)
    assert (a["record"], a["odb_sha256"]) == ("1" * 64, X)
    assert "candidate waiting: KV a" in err and "SWAP VIA DIE-BOUND PIN" not in err


def test_a_die_fit_row_for_another_database_or_unit_does_not_authorise_the_swap(tmp_path, capsys):
    lanes = seed_required_ledgers(tmp_path)
    cache = tmp_path / "c.json"
    cache.write_text(json.dumps(CACHE))
    S.write([item("a", record="1" * 64, odb_sha256=X, generated="1")], cache, tmp_path, "t1")
    (lanes / "DIE-BOUND.tsv").write_text("# seeded\nKV\ta\t%s\tpin\n" % Y)
    (lanes / "DIE-FIT.tsv").write_text(fit_rows(("a", X), ("b", Y)) + "QC\ta\tyes\tno\t%s\tFITS\t0\t0\t0\n" % Y[:12])     # FITS rows exist, but for the counted database of a, for another unit, and for another DIE
    capsys.readouterr()
    rows = S.write([item("a", record="1" * 64, odb_sha256=X, generated="1"), item("a", record="2" * 64, odb_sha256=Y, generated="2")], cache, tmp_path, "t2")
    assert by_unit(rows)["a"]["odb_sha256"] == X and "SWAP VIA DIE-BOUND PIN" not in capsys.readouterr().err


def test_die_fit_fits_reads_only_fits_rows_and_a_missing_file_is_empty(tmp_path):
    f = tmp_path / "DIE-FIT.tsv"
    assert S.die_fit_fits(f) == set()
    f.write_text("# header\ndie\tunit\tstage1\tsigned\tdb\tverdict\tmissing\nQC\tu1\tyes\tyes\t5e4d3826ac1c\tFITS\t0\nQC\tu2\tyes\tno\t111111111111\tMISMATCH\t3\nshort\n")
    assert S.die_fit_fits(f) == {("QC", "u1", "5e4d3826ac1c")}


def test_die_fit_fits_takes_the_newest_row_of_a_key(tmp_path):
    """PLAN-SUPERSEDE: DIE-FIT.tsv only grows; old FITS + newer MISFIT = not FITS, old MISFIT + newer FITS = FITS, whatever the order of other keys"""
    f = tmp_path / "DIE-FIT.tsv"
    h = "# header\ndie\tunit\tstage1\tsigned\tdb\tverdict\tmissing\n"
    f.write_text(h + "QC\tu1\tyes\tyes\t5e4d3826ac1c\tFITS\t0\nQC\tu2\tyes\tno\t111111111111\tFITS\t0\nQC\tu1\tyes\tyes\t5e4d3826ac1c\tMISSING\t2\n")
    assert S.die_fit_fits(f) == {("QC", "u2", "111111111111")}
    f.write_text(h + "QC\tu1\tyes\tyes\t5e4d3826ac1c\tMISSING\t2\nQC\tu2\tyes\tno\t111111111111\tFITS\t0\nQC\tu1\tyes\tyes\t5e4d3826ac1c\tFITS\t0\n")
    assert S.die_fit_fits(f) == {("QC", "u1", "5e4d3826ac1c"), ("QC", "u2", "111111111111")}


def test_die_fit_fits_reads_a_row_with_exactly_six_columns(tmp_path):
    f = tmp_path / "DIE-FIT.tsv"
    f.write_text("# header\nQC\tu1\tyes\tyes\t5e4d3826ac1c\tFITS\n")                                       # verdict is column 6; a shorter tail must not hide it
    assert S.die_fit_fits(f) == {("QC", "u1", "5e4d3826ac1c")}


def test_a_die_bound_pin_to_the_counted_database_holds_the_counted_record(tmp_path, capsys):
    """a pin to the database the unit is counted on is no authorisation to change its record: a newer record of ANOTHER database still waits"""
    a, lanes, err = _pin_run(tmp_path, X, capsys)
    assert (a["record"], a["odb_sha256"]) == ("1" * 64, X)
    assert "SWAP VIA DIE-BOUND PIN" not in err and S.SWAP_TEXT not in (lanes / "COUNT-CHANGES.tsv").read_text() if (lanes / "COUNT-CHANGES.tsv").exists() else True


def test_a_counted_record_that_left_the_candidates_is_announced(tmp_path, capsys):
    """review of #310 F2: the counted record vanished from the candidates (evidence lost, a hold, an index flap): the unit swaps, and it is said"""
    lanes = seed_required_ledgers(tmp_path)
    cache = tmp_path / "c.json"
    cache.write_text(json.dumps(CACHE))
    S.write([item("a", record="1" * 64, odb_sha256=X, generated="1")], cache, tmp_path, "t1")
    capsys.readouterr()
    rows = S.write([item("a", record="2" * 64, odb_sha256=Y, generated="2")], cache, tmp_path, "t2")
    err = capsys.readouterr().err
    assert by_unit(rows)["a"]["record"] == "2" * 64
    assert "COUNTED RECORD LEFT THE CANDIDATES: unit KV a counted record %s -> %s" % ("1" * 12, "2" * 12) in err
    assert "COUNTED RECORD LEFT THE CANDIDATES: 1 unit(s)" in (lanes / "PUBLISHED-COUNT.txt").read_text()


def test_no_baseline_switches_the_swap_guard_off_loudly(tmp_path):
    """review of #310 F3"""
    lanes = seed_required_ledgers(tmp_path)
    cache = tmp_path / "c.json"
    cache.write_text(json.dumps(CACHE))
    S.write([item("a", record="1" * 64, odb_sha256=X)], cache, tmp_path, "t1")
    assert "SWAP GUARD OFF: no baseline" in (lanes / "PUBLISHED-COUNT.txt").read_text()
    S.write([item("a", record="1" * 64, odb_sha256=X)], cache, tmp_path, "t2")
    assert "SWAP GUARD OFF" not in (lanes / "PUBLISHED-COUNT.txt").read_text()


def test_the_guard_holds_an_unsigned_unit_and_never_holds_a_first_time_unit(tmp_path, capsys):
    """review of #310 survivors: signed=no unit (b) is held too; a unit with no earlier counted record is not held"""
    lanes = seed_required_ledgers(tmp_path)
    cache = tmp_path / "c.json"
    cache.write_text(json.dumps(CACHE))
    S.write([item("b", record="1" * 64, odb_sha256=X, generated="1")], cache, tmp_path, "t1")
    capsys.readouterr()
    rows = S.write([item("b", record="1" * 64, odb_sha256=X, generated="1"), item("b", record="2" * 64, odb_sha256=Y, generated="2"),
                    item("c", record="3" * 64, odb_sha256="9" * 64, generated="1"), item("c", record="4" * 64, odb_sha256="8" * 64, generated="2")], cache, tmp_path, "t2")
    by = by_unit(rows)
    assert (by["b"]["stage1"], by["b"]["record"]) == ("yes", "1" * 64) and "candidate waiting: KV b" in capsys.readouterr().err        # unsigned, counted: held
    assert by["c"]["record"] == "4" * 64                                                                                              # first appearance: the pick, not a hold


def _ev(tmp_path):
    """a coord tree holding the evidence files the test gate texts cite (the writer opens them and stores their sha)"""
    d = tmp_path / "ev" / "lanes" / "evidence"
    d.mkdir(parents=True, exist_ok=True)
    for n in ("KV-TRIM-GATE.tsv", "KV-TRIM-GATE-v3n.tsv"):
        (d / n).write_text("gate evidence %s\n" % n)
    return tmp_path / "ev"


def _index(tmp_path, rows):
    head = "die\telement\tkind\trecord\tdb\trtx_db\tsize\tsha256\tpack\tmeta\tstatus\tsrc\n"
    body = "".join("\t".join([d, e, "t", r, "", "", "1", "x" * 64, "", "", "", ""]) + "\n" for d, e, r in rows)
    p = tmp_path / "idx.json"
    p.write_text(json.dumps({"agidock_index_tsv": head + body}))
    return p


def test_the_swap_allowed_writer_is_dry_run_validated_and_atomic(tmp_path):
    import swap_allowed
    import pytest
    r2 = "2" * 64
    gate = "96 nm gate: 0 new markers, lanes/evidence/KV-TRIM-GATE-v3n.tsv"
    idx = _index(tmp_path, [("qwen_kvsys", "a", r2)])
    lanes = tmp_path / "lanes"
    row, bak = swap_allowed.append(lanes, "KV", "a", r2, gate, index=idx, write=False, author="t", coord=_ev(tmp_path))
    assert bak is None and not (lanes / "SWAP-ALLOWED.tsv").exists()                              # dry run writes nothing
    row, bak = swap_allowed.append(lanes, "KV", "a", r2, gate, index=idx, author="count-audit", now=0, coord=_ev(tmp_path))
    f = (lanes / "SWAP-ALLOWED.tsv").read_text().splitlines()
    import hashlib
    esha = hashlib.sha256((_ev(tmp_path) / "lanes/evidence/KV-TRIM-GATE-v3n.tsv").read_bytes()).hexdigest()
    assert f[1] == row and row.split("\t")[3:] == [gate, "count-audit", "1970-01-01T00:00:00Z", esha, "lanes/evidence/KV-TRIM-GATE-v3n.tsv"] and bak is None            # the sha of the opened file is stored
    assert swap_allowed.read(lanes)[0] == {("KV", "a", r2)}
    for bad, why in ((("KV", "ghost", r2, gate), "not a unit of the archive index"), (("KV", "a", "5" * 64, gate), "not in the archive index"),
                     (("KV", "a", "5" * 12, gate), "64 lowercase hex"), (("KV", "a", "6" * 64, "short lanes/x"), ">= 20 chars"),
                     (("KV", "a", "6" * 64, "a long enough gate text with no path at all"), "cite the gate"), (("", "a", r2, gate), "required")):
        with pytest.raises(ValueError, match=why):
            swap_allowed.append(lanes, *bad, index=idx, coord=_ev(tmp_path))
    with pytest.raises(ValueError, match="already allowed"):
        swap_allowed.append(lanes, "KV", "a", r2, gate, index=idx, coord=_ev(tmp_path))
    idx2 = _index(tmp_path, [("qwen_kvsys", "a", r2), ("qwen_kvsys", "a", "6" * 64)])
    row2, bak = swap_allowed.append(lanes, "KV", "a", "6" * 64, gate, index=idx2, now=5, coord=_ev(tmp_path))
    assert bak is not None and bak.read_text().count("\n") == 2 and len((lanes / "SWAP-ALLOWED.tsv").read_text().splitlines()) == 3      # backup of the old, one row added
    (lanes / "SWAP-ALLOWED.tsv").write_text((lanes / "SWAP-ALLOWED.tsv").read_text().rstrip("\n"))                                       # a torn last row
    with pytest.raises(ValueError, match="torn last row"):
        swap_allowed.append(lanes, "KV", "a", "7" * 64, gate, index=_index(tmp_path, [("qwen_kvsys", "a", "7" * 64)]), coord=_ev(tmp_path))


def test_a_pin_to_the_counted_database_does_not_authorise_a_newer_record_of_it(tmp_path, capsys):
    """review of #310 F1 (mutant): the pin authorises moving to ANOTHER database only; a newer record of the counted database still waits for its SWAP-ALLOWED row"""
    lanes = seed_required_ledgers(tmp_path)
    cache = tmp_path / "c.json"
    cache.write_text(json.dumps(CACHE))
    S.write([item("a", record="1" * 64, odb_sha256=X, generated="1")], cache, tmp_path, "t1")
    (lanes / "DIE-BOUND.tsv").write_text("# seeded\nKV\ta\t%s\tCOORD R83 pin (test)\n" % X)
    capsys.readouterr()
    rows = S.write([item("a", record="1" * 64, odb_sha256=X, generated="1"), item("a", record="3" * 64, odb_sha256=X, generated="2")], cache, tmp_path, "t2")
    a, err = by_unit(rows)["a"], capsys.readouterr().err
    assert (a["record"], a["odb_sha256"]) == ("1" * 64, X) and "candidate waiting: KV a" in err and "SWAP VIA DIE-BOUND PIN" not in err


def test_the_writer_takes_the_tally_die_names_and_refuses_the_archive_names(tmp_path):
    """review of #310 P1: the archive index names dies s81 / s81_head / qwen_compute / qwen_kvsys, the tally and the reader KV / S81 / HEAD / QC: a row the writer
    accepts must be a row the reader matches"""
    import swap_allowed
    import pytest
    r2 = "2" * 64
    gate = "96 nm gate: 0 new markers, lanes/evidence/KV-TRIM-GATE-v3n.tsv"
    for tally, archive in (("KV", "qwen_kvsys"), ("QC", "qwen_compute"), ("HEAD", "s81_head"), ("S81", "s81")):
        (tmp_path / tally).mkdir()
        idx = _index(tmp_path / tally, [(archive, "u", r2)])
        row, _ = swap_allowed.append(tmp_path / tally / "lanes", tally, "u", r2, gate, index=idx, coord=_ev(tmp_path))
        assert row.split("\t")[0] == tally and (tally, "u", r2) in swap_allowed.read(tmp_path / tally / "lanes")[0]        # what the writer wrote is what the reader reads
        with pytest.raises(ValueError, match="use %s, not the archive name %s" % (tally, archive)):
            swap_allowed.append(tmp_path / tally / "lanes2", archive, "u", r2, gate, index=idx, coord=_ev(tmp_path))
    with pytest.raises(ValueError, match="tally's name"):
        swap_allowed.append(tmp_path / "x", "XX", "u", r2, gate, coord=_ev(tmp_path))


def _blank_the_record(lanes, unit):
    """the live baseline of 59 units: counted, record column blank (the database sha is the identity)"""
    for name in ("STAGE1-TALLY.tsv", ".tally.last"):
        p = lanes / name
        out, head = [], None
        for ln in p.read_text().split("\n"):
            f = ln.split("\t")
            if ln and not ln.startswith("#"):
                if head is None:
                    head = f
                elif f[1] == unit:
                    f[head.index("record")] = ""
            out.append("\t".join(f))
        p.write_text("\n".join(out))


def test_a_unit_counted_with_a_blank_record_is_guarded_by_its_database(tmp_path, capsys):
    """review of #310 P1 (2): 59 live units are counted with a blank record; the guard used the record id and was off for them (no pin label, no header note, no cause)"""
    lanes = seed_required_ledgers(tmp_path)
    cache = tmp_path / "c.json"
    cache.write_text(json.dumps(CACHE))
    S.write([item("a", record="1" * 64, odb_sha256=X, generated="1")], cache, tmp_path, "t1")
    _blank_the_record(lanes, "a")
    capsys.readouterr()
    # a candidate on ANOTHER database waits (it is newer and would have been picked)
    rows = S.write([item("a", record="1" * 64, odb_sha256=X, generated="1"), item("a", record="2" * 64, odb_sha256=Y, generated="2")], cache, tmp_path, "t2")
    a, err = by_unit(rows)["a"], capsys.readouterr().err
    assert a["odb_sha256"] == X and "candidate waiting: KV a" in err
    # a DIE-BOUND pin to that database moves the unit, and says so
    _blank_the_record(lanes, "a")
    (lanes / "DIE-BOUND.tsv").write_text("# seeded\nKV\ta\t%s\tCOORD R83 pin (test)\n" % Y)
    (lanes / "DIE-FIT.tsv").write_text(fit_rows(("a", Y)))
    capsys.readouterr()
    rows = S.write([item("a", record="1" * 64, odb_sha256=X, generated="1"), item("a", record="2" * 64, odb_sha256=Y, generated="2")], cache, tmp_path, "t3")
    a, err = by_unit(rows)["a"], capsys.readouterr().err
    assert (a["record"], a["odb_sha256"]) == ("2" * 64, Y) and "SWAP VIA DIE-BOUND PIN: unit KV a counted record %s" % X[:12] in err
    assert "; SWAP VIA DIE-BOUND PIN" in (lanes / "COUNT-CHANGES.tsv").read_text() and "SWAP VIA DIE-BOUND PIN: 1 unit(s)" in (lanes / "PUBLISHED-COUNT.txt").read_text()
    # a newer record of the SAME database is no change of identity: not held
    lanes2 = seed_required_ledgers(tmp_path / "same")
    cache2 = tmp_path / "same" / "c.json"
    cache2.write_text(json.dumps(CACHE))
    S.write([item("a", record="1" * 64, odb_sha256=X, generated="1")], cache2, tmp_path / "same", "t1")
    _blank_the_record(lanes2, "a")
    rows = S.write([item("a", record="1" * 64, odb_sha256=X, generated="1"), item("a", record="3" * 64, odb_sha256=X, generated="2")], cache2, tmp_path / "same", "t2")
    assert by_unit(rows)["a"]["odb_sha256"] == X


def test_a_baseline_row_that_was_not_counted_is_never_held(tmp_path, capsys):
    """review of #310 survivor M5: a baseline row with stage1=no that still carries a record must not be held"""
    lanes = seed_required_ledgers(tmp_path)
    cache = tmp_path / "c.json"
    cache.write_text(json.dumps(CACHE))
    S.write([item("a", record="1" * 64, odb_sha256=X, generated="1")], cache, tmp_path, "t1")
    for name in ("STAGE1-TALLY.tsv", ".tally.last"):
        p = lanes / name
        head, out = None, []
        for ln in p.read_text().split("\n"):
            f = ln.split("\t")
            if ln and not ln.startswith("#"):
                if head is None:
                    head = f
                elif f[1] == "a":
                    f[head.index("stage1")] = "no"                 # not counted before, record id still there
            out.append("\t".join(f))
        p.write_text("\n".join(out))
    capsys.readouterr()
    rows = S.write([item("a", record="1" * 64, odb_sha256=X, generated="1"), item("a", record="2" * 64, odb_sha256=Y, generated="2")], cache, tmp_path, "t2")
    assert by_unit(rows)["a"]["record"] == "2" * 64 and "candidate waiting" not in capsys.readouterr().err

def _obligation_run(tmp_path, text, sha):
    """real publish path (S.write) of unit KV d with a DIE-OBLIGATION row `text`; the counted database is `sha`"""
    lanes = seed_required_ledgers(tmp_path)
    (lanes / "DIE-OBLIGATION.tsv").write_text("# seeded\nKV\td\t%s\n" % text)
    cache = tmp_path / "c.json"
    cache.write_text(json.dumps(CACHE))
    rows = S.write([item("mod_d", src="x:/ECTLK/q3__302.4x172.8/signoff.json", odb_sha256=sha)], cache, tmp_path, "now")
    return by_unit(rows)["d"], lanes


def test_a_drc_fail_obligation_mark_binds_to_the_database_it_names(tmp_path, capsys):
    """COORD R83 (w2104) + review of #308: the mark text names odb 06ee51d397ee, the counted database is 346edbc7: the mark asserted a binding it never checked"""
    counted = "346edbc7" + "1" * 56
    stale = "DRC FAIL: 1 real marker (fresh drc_truth, odb 06ee51d397ee = the counted database; EXTRACTED)"
    d, lanes = _obligation_run(tmp_path / "stale", stale, counted)
    assert d["stage1"] == "yes" and d["die_obligation"] == "DRC FAIL MARK DROPPED: named db 06ee51d397ee != counted 346edbc71111"   # visible on the unit, no 'DRC FAIL:'
    assert "DRC FAIL:" not in d["die_obligation"]
    assert "names odb 06ee51d397ee, counted database is 346edbc71111" in capsys.readouterr().err
    assert "DRC FAIL:" not in (lanes / "MARKS-TO-CLEAR.tsv").read_text()
    for name, text in (("full", "DRC FAIL: 1 real marker (odb %s = the counted database)" % counted),            # 64-hex name, equal
                       ("short", "DRC FAIL: 1 real marker (odb 346edbc7 = the counted database)"),                # 8-hex name, equal
                       ("12", "DRC FAIL: 1 real marker (odb 346edbc71111 = the counted database)"),
                       ("two-old-first", "DRC FAIL: 1 real marker (was odb 06ee51d397ee; odb 346edbc71111 = counted)"),   # names two, the counted one second
                       ("two-new-first", "DRC FAIL: 1 real marker (odb 346edbc71111 = counted; was odb 06ee51d397ee)"),   # names two, the counted one first
                       ("prefixed", "owner note: DRC FAIL: 1 real marker (odb 346edbc71111)")):                    # the consumers match with `in`, anywhere
        d, _ = _obligation_run(tmp_path / name, text, counted)
        assert d["die_obligation"] == text, name
    for name, text in (("short", "DRC FAIL: 1 real marker (odb 06ee51d3 = the counted database)"),                  # 8-hex name, other database
                       ("two", "DRC FAIL: 1 real marker (odb 06ee51d397ee; also odb 1234567890ab)"),               # names two, neither is counted
                       ("prefixed", "owner note: DRC FAIL: 1 real marker (odb 06ee51d397ee = the counted database)")):    # the 7 live prefixed marks (cbn_q00 ...)
        d, _ = _obligation_run(tmp_path / ("s" + name), text, counted)
        assert d["die_obligation"].startswith("DRC FAIL MARK DROPPED: named db"), name
    nameless = "DRC FAIL: 1 real marker (fresh drc_truth, EXTRACTED)"
    d, _ = _obligation_run(tmp_path / "nameless", nameless, counted)
    assert d["die_obligation"] == "DRC FAIL MARK UNBOUND (names no db); " + nameless and "DRC FAIL:" in d["die_obligation"]      # still a FAIL for drc_state
    d, _ = _obligation_run(tmp_path / "short-hex", "DRC FAIL: 1 real marker after odb 12 cells", counted)
    assert d["die_obligation"].startswith("DRC FAIL MARK UNBOUND")                                                  # 'odb 12' is not a database name
    other = "die ties 105 straps (odb 06ee51d397ee)"
    d, _ = _obligation_run(tmp_path / "other", other, counted)
    assert d["die_obligation"] == other                                                                             # only the DRC FAIL mark is bound
    import tally_marks as M
    assert M.bound_obligation(stale, "") == stale                                                                   # no counted database: unchanged
    base, _ = _obligation_run(tmp_path / "base", "die ties 105 straps", counted)
    stale_row, _ = _obligation_run(tmp_path / "stale2", stale, counted)
    assert (base["stage1"], base["signed"]) == (stale_row["stage1"], stale_row["signed"])


def test_the_strict_drc_alternative_shows_the_unknown_after_drop_count(tmp_path):
    """review of #308 / #316: five units: proven, failed, never-marked unknown, stale-dropped unknown (all signed) and a NON-signed unit with a dropped mark.  The exact
    counts are asserted in both files, so a count of every unit, of the proven or failed ones, of every unknown as dropped, or of non-signed rows is caught"""
    lanes = seed_required_ledgers(tmp_path)
    ev = lanes / "evidence" / "SIGNED-DRC-SWEEP2"
    ev.mkdir(parents=True, exist_ok=True)
    sha = {n: "%d" % i * 64 for i, n in enumerate(("u1", "u2", "u3", "u4", "u5"), 1)}
    (ev / "results.tsv").write_text("# seeded\n" + "".join("x\t%s\tOK\t%d\n" % (sha["u1"], 0) + "x\t%s\tOK\t%d\n" % (sha["u2"], 5) for _ in (0,)))     # u1 judged 0, u2 judged 5
    stale = "DRC FAIL: 1 real marker (fresh drc_truth, odb 06ee51d397ee = the counted database)"
    (lanes / "DIE-OBLIGATION.tsv").write_text("# seeded\nKV\tu4\t%s\nKV\tu5\t%s\n" % (stale, stale))
    cache = tmp_path / "c.json"
    names = {n: None for n in sha}
    cache.write_text(json.dumps({"plans": {"p": {"die": "qwen_kvsys", "plan_types": names, "signed_types": {n: [] for n in ("u1", "u2", "u3", "u4")},
                                                  "abutment_credited": {}, "designs": {}, "signed_designs": {}}}}))
    src = "x:/ECTLK/q3__302.4x172.8/signoff.json"
    rows = S.write([item(n, src=src, odb_sha256=sha[n], drc_router=0) for n in sha], cache, tmp_path, "now")
    by = by_unit(rows)
    assert [(n, by[n]["stage1"], by[n]["signed"]) for n in sha] == [(n, "yes", "yes" if n != "u5" else "no") for n in sha]
    assert by["u4"]["die_obligation"].startswith("DRC FAIL MARK DROPPED") and by["u5"]["die_obligation"].startswith("DRC FAIL MARK DROPPED")
    for name in ("STAGE1-SUMMARY.txt", "PUBLISHED-COUNT.txt"):
        text = (lanes / name).read_text()
        line = [ln for ln in text.splitlines() if ln.startswith("STRICT-DRC UNKNOWN AFTER DROP")]
        # signed: u1 proven, u2 failed (withheld), u3 unknown never marked, u4 unknown stale-dropped; u5 is not signed: it is not counted anywhere here
        assert line == ["STRICT-DRC UNKNOWN AFTER DROP: 2 signed units kept in the strict-DRC total are DRC unknown (no judged sweep on the counted database); 1 of these had a "
                        "stale DRC FAIL mark dropped (die_obligation 'DRC FAIL MARK DROPPED'): the strict total is more optimistic only about those 1"], (name, line)
    text = (lanes / "PUBLISHED-COUNT.txt").read_text()
    assert text.index("STRICT-DRC SIGNED TOTAL") < text.index("STRICT-DRC UNKNOWN AFTER DROP")                 # shown beside the strict total


def test_the_writer_opens_the_cited_file(tmp_path):
    """R84 I4 / K4: the shape check accepted any 'a/b'; the writer now opens the cited file under the coord tree and stores its sha"""
    import swap_allowed
    import pytest
    r2 = "2" * 64
    idx = _index(tmp_path, [("qwen_kvsys", "a", r2)])
    ev = _ev(tmp_path)
    gate = lambda p: "96 nm gate PASS, 0 new markers, cited in %s" % p
    for bad in ("lanes/evidence/NOT-THERE.tsv", "lanes/evidence/", "../outside/x.tsv", "etc/passwd"):
        with pytest.raises(ValueError, match="does not exist as a file|cites no path|outside the coord tree"):
            swap_allowed.append(tmp_path / "w1" / "lanes", "KV", "a", r2, gate(bad), index=idx, coord=ev)
    outside = tmp_path / "outside"
    outside.mkdir()
    (outside / "x.tsv").write_text("outside the coord tree\n")
    with pytest.raises(ValueError, match="outside the coord tree"):
        swap_allowed.append(tmp_path / "w2" / "lanes", "KV", "a", r2, gate("../outside/x.tsv"), index=idx, coord=ev)               # a path out of the tree is not evidence
    row, _ = swap_allowed.append(tmp_path / "w3" / "lanes", "KV", "a", r2, gate("lanes/evidence/KV-TRIM-GATE.tsv"), index=idx, coord=ev)
    import hashlib
    assert row.split("\t")[-2] == hashlib.sha256((ev / "lanes/evidence/KV-TRIM-GATE.tsv").read_bytes()).hexdigest() and row.split("\t")[-1] == "lanes/evidence/KV-TRIM-GATE.tsv"      # sha AND path stored


def test_list_waiting_prints_what_the_publish_held_back(tmp_path, capsys):
    """R84 I6: better-evidence candidates waited with no list: every publish writes lanes/CANDIDATES-WAITING.tsv; `swap_allowed.py list-waiting` prints it"""
    import swap_allowed
    lanes = seed_required_ledgers(tmp_path)
    cache = tmp_path / "c.json"
    cache.write_text(json.dumps(CACHE))
    S.write([item("a", record="1" * 64, odb_sha256=X, generated="1")], cache, tmp_path, "t1")
    S.write([item("a", record="1" * 64, odb_sha256=X, generated="1"), item("a", record="2" * 64, odb_sha256=Y, generated="2")], cache, tmp_path, "t2")
    text = swap_allowed.waiting_text(lanes)
    row = [ln for ln in text.splitlines() if ln.startswith("KV\ta\t")]
    assert len(row) == 1 and row[0].split("\t")[:5] == ["KV", "a", "1" * 64, "2" * 64, Y] and "timing=no drc=no" in row[0] and row[0].endswith("NO-ROW") and row[0].split("\t")[-2] == "2"
    S.write([item("a", record="1" * 64, odb_sha256=X, generated="1")], cache, tmp_path, "t3")                       # nothing waits any more
    assert "no candidate is waiting" in swap_allowed.waiting_text(lanes)
    assert "no CANDIDATES-WAITING.tsv" in swap_allowed.waiting_text(tmp_path / "nowhere")


def test_the_cited_file_is_the_first_path_and_a_real_non_empty_evidence_file(tmp_path):
    """review of #327: a later real path must not stand in for the first one, a zero-byte file and the ledger itself are not evidence"""
    import swap_allowed
    import pytest
    r2 = "2" * 64
    idx = _index(tmp_path, [("qwen_kvsys", "a", r2)])
    ev = _ev(tmp_path)
    (ev / "lanes/evidence/EMPTY.tsv").write_text("")
    (ev / "lanes/SWAP-ALLOWED.tsv").write_text("# the ledger\n")
    for gate, why in (("gate PASS lanes/evidence/FAKE.txt and also lanes/evidence/KV-TRIM-GATE.tsv", "FIRST path"),          # a later real token never stands in
                      ("gate PASS lanes/evidence/FAKE.txt and also lanes/SWAP-ALLOWED.tsv", "FIRST path"),
                      ("gate PASS cited lanes/evidence/EMPTY.tsv", "is empty"),
                      ("gate PASS cited lanes/SWAP-ALLOWED.tsv", "is not evidence"),
                      ("gate PASS cited, no path at all in this text", "cite")):
        with pytest.raises(ValueError, match=why):
            swap_allowed.append(tmp_path / "w" / "lanes", "KV", "a", r2, gate, index=idx, coord=ev)
    row, _ = swap_allowed.append(tmp_path / "w" / "lanes", "KV", "a", r2, "gate PASS lanes/evidence/KV-TRIM-GATE.tsv, then lanes/evidence/EMPTY.tsv", index=idx, coord=ev, write=False)
    assert row.split("\t")[-1] == "lanes/evidence/KV-TRIM-GATE.tsv"                                  # the first token is the cited one


def test_the_coord_tree_defaults_to_the_lanes_parent_not_the_cwd(tmp_path, monkeypatch):
    import swap_allowed
    r2 = "2" * 64
    idx = _index(tmp_path, [("qwen_kvsys", "a", r2)])
    (tmp_path / "lanes" / "evidence").mkdir(parents=True)
    (tmp_path / "lanes" / "evidence" / "G.tsv").write_text("evidence\n")
    elsewhere = tmp_path / "elsewhere"
    elsewhere.mkdir()
    monkeypatch.chdir(elsewhere)                                                                       # the cwd holds no evidence: only the lanes parent does
    row, _ = swap_allowed.append(tmp_path / "lanes", "KV", "a", r2, "gate PASS lanes/evidence/G.tsv ok", index=idx, write=False)
    assert row.split("\t")[-1] == "lanes/evidence/G.tsv"


def test_list_waiting_verb_rows_generated_column_and_row_exists_are_keyed_on_the_candidate(tmp_path, capsys, monkeypatch):
    monkeypatch.setenv("COUNT_COORD_ALLOW_NONHUB", "1")
    import swap_allowed
    lanes = tmp_path / "lanes"
    lanes.mkdir()
    cand, counted = "2" * 64, "1" * 64
    (lanes / "CANDIDATES-WAITING.tsv").write_text("# t die\tunit\tcounted\tcandidate\tdb\ttier\tgenerated\nKV\ta\t%s\t%s\t%s\ttiming=no drc=no\t2026-12-18T10:00\nKV\tb\t%s\t%s\t%s\ttiming=yes drc=yes\t7\n"
                                                  % (counted, cand, "8" * 64, counted, "3" * 64, "9" * 64))
    (lanes / "SWAP-ALLOWED.tsv").write_text("# h\nKV\ta\t%s\tgate text lanes/x/y\nKV\tb\t%s\tgate text lanes/x/y\n" % (cand, counted))   # a: names the candidate; b: names its COUNTED record
    text = swap_allowed.waiting_text(lanes)
    rows = {ln.split("\t")[1]: ln for ln in text.splitlines() if ln.startswith("KV\t")}
    assert rows["a"].endswith("\tROW-EXISTS") and rows["b"].endswith("\tNO-ROW")                         # keyed on the candidate record, not the counted one
    assert "2026-12-18T10:00" in rows["a"] and "\t7\t" in rows["b"]                                      # the generated column is kept
    assert swap_allowed.main(["list-waiting", "--coord", str(tmp_path)]) == 0                          # the verb is dispatched
    assert "ROW-EXISTS" in capsys.readouterr().out


def test_the_append_holds_the_lock(tmp_path):
    """review of #327: a writer that does not take the lock can interleave with another: a held lock must make add wait"""
    import fcntl
    import threading
    import time
    import swap_allowed
    r2 = "2" * 64
    idx = _index(tmp_path, [("qwen_kvsys", "a", r2)])
    ev = _ev(tmp_path)
    lanes = tmp_path / "wl" / "lanes"
    lanes.mkdir(parents=True)
    done = []
    with open(lanes / ".swap-allowed.lock", "w") as held:
        fcntl.flock(held, fcntl.LOCK_EX)
        t = threading.Thread(target=lambda: (swap_allowed.append(lanes, "KV", "a", r2, "gate PASS lanes/evidence/KV-TRIM-GATE.tsv", index=idx, coord=ev), done.append(1)), daemon=True)
        t.start()
        time.sleep(0.4)
        assert not done and not (lanes / "SWAP-ALLOWED.tsv").exists()                                  # blocked while the lock is held
    t.join(5)
    assert done and (lanes / "SWAP-ALLOWED.tsv").exists()


def _two_units_publish(tmp_path, capsys, second_items, ledgers=None, blank=()):
    """publish a and b counted on r1/X and r2/X2, then again with `second_items`; returns (rows, lanes, stderr of the second publish)"""
    lanes = seed_required_ledgers(tmp_path)
    cache = tmp_path / "c.json"
    cache.write_text(json.dumps(CACHE))
    X2 = "6" * 64
    S.write([item("a", record="1" * 64, odb_sha256=X, generated="1"), item("b", record="2" * 64, odb_sha256=X2, generated="1")], cache, tmp_path, "t1")
    for u in blank:
        _blank_the_record(lanes, u)
    for name, text in (ledgers or {}).items():
        (lanes / name).write_text(text)
    capsys.readouterr()
    rows = S.write(second_items(X2), cache, tmp_path, "t2")
    return rows, lanes, capsys.readouterr().err


def test_the_header_names_every_left_unit_and_every_pin_swap(tmp_path, capsys):
    """R84 I1/I2: 'first: <unit>' hid the second unit; every unit is named by unit in the header line"""
    rows, lanes, err = _two_units_publish(tmp_path / "left", capsys, lambda X2: [item("a", record="3" * 64, odb_sha256=Y, generated="2"), item("b", record="4" * 64, odb_sha256="7" * 64, generated="2")])
    head = (lanes / "PUBLISHED-COUNT.txt").read_text()
    assert "COUNTED RECORD LEFT THE CANDIDATES: 2 unit(s): KV a %s -> %s, KV b %s -> %s" % ("1" * 12, "3" * 12, "2" * 12, "4" * 12) in head
    assert "first:" not in head.split("COUNTED RECORD LEFT")[1].split("\n")[0]
    pins = "# seeded\nKV\ta\t%s\tpin a\nKV\tb\t%s\tpin b\n" % (Y, "7" * 64)
    rows, lanes, err = _two_units_publish(tmp_path / "pin", capsys, lambda X2: [item("a", record="1" * 64, odb_sha256=X, generated="1"), item("a", record="3" * 64, odb_sha256=Y, generated="2"),
                                                                           item("b", record="2" * 64, odb_sha256=X2, generated="1"), item("b", record="4" * 64, odb_sha256="7" * 64, generated="2")],
                                          ledgers={"DIE-BOUND.tsv": pins, "DIE-FIT.tsv": fit_rows(("a", Y), ("b", "7" * 64))})
    head = (lanes / "PUBLISHED-COUNT.txt").read_text()
    assert "SWAP VIA DIE-BOUND PIN: 2 unit(s): KV a %s -> %s, KV b %s -> %s" % ("1" * 12, "3" * 12, "2" * 12, "4" * 12) in head


def test_a_duplicate_die_bound_key_is_announced_and_the_last_row_wins(tmp_path, capsys):
    """R84 K6: w457 / w517 had two rows each; the old rows only hid behind file order"""
    dup = "# seeded\nKV\ta\t%s\told pin\nKV\ta\t%s\tnew pin\n" % (X, Y)
    rows, lanes, err = _two_units_publish(tmp_path, capsys, lambda X2: [item("a", record="1" * 64, odb_sha256=X, generated="1"), item("a", record="3" * 64, odb_sha256=Y, generated="2"),
                                                                       item("b", record="2" * 64, odb_sha256=X2, generated="1")], ledgers={"DIE-BOUND.tsv": dup, "DIE-FIT.tsv": fit_rows(("a", Y))})
    assert "DIE-BOUND DUPLICATE KEYS (the last row wins): KV a %s -> %s" % (X[:12], Y[:12]) in err
    assert "DIE-BOUND DUPLICATE KEYS: 1 unit(s): KV a %s -> %s" % (X[:12], Y[:12]) in (lanes / "PUBLISHED-COUNT.txt").read_text()
    assert by_unit(rows)["a"]["odb_sha256"] == Y                                                                     # the last row won
    same = "# seeded\nKV\ta\t%s\tpin\nKV\ta\t%s\tsame pin again\n" % (X, X)                                           # a repeated identical row is not a conflict
    rows, lanes, err = _two_units_publish(tmp_path / "same", capsys, lambda X2: [item("a", record="1" * 64, odb_sha256=X, generated="1"), item("b", record="2" * 64, odb_sha256=X2, generated="1")],
                                          ledgers={"DIE-BOUND.tsv": same})
    assert "DUPLICATE KEYS" not in err


def test_a_unit_whose_database_is_set_after_the_pick_is_not_a_left_alarm():
    """R84 K11: w515 printed COUNTED RECORD LEFT every hour: SIGNED-VERIFIED writes its counted database AFTER the pick, so the pick-time database differs.
    The filter runs on the final rows of the real publish (the header test above publishes through S.write); here its rule, unit by unit"""
    left = [("QC", "w515", X[:12], "", X), ("KV", "a", "1" * 12, "3" * 12, X), ("KV", "b", "2" * 12, "4" * 12, ""), ("KV", "gone", "5" * 12, "6" * 12, X), ("KV", "c", "7" * 12, "8" * 12, "")]
    rows = [dict(die="QC", unit="w515", odb_sha256=X), dict(die="KV", unit="a", odb_sha256=Y), dict(die="KV", unit="b", odb_sha256=X), dict(die="KV", unit="c", odb_sha256="")]
    assert S.drop_false_left(left, rows) == left[1:]            # w515 still carries its counted database: dropped; a moved to Y: kept; b has no counted database: kept; gone has no row: kept
    assert S.drop_false_left([], rows) == []


def test_the_w515_shape_through_the_real_publish_is_not_a_left_alarm(tmp_path, capsys):
    """review of #324 S1: the false alarm needs the real shape: every routed record of the unit is held, the unit is signed, the only unheld candidate is a hash-less
    signed export (so the basis is SIGNOFF and the pick-time database is Z), and SIGNED-VERIFIED writes the counted database X AFTER the pick.  Deleting the
    drop_false_left call must turn this red"""
    Z = "9" * 64
    lanes = seed_required_ledgers(tmp_path)
    (lanes / "COUNT-DO-NOT-COUNT.tsv").write_text("db:%s\tHOLD\tKNOWN-DEFECT[C-SUPERSEDED-EXPORT] replaced ODB %s\n" % (Y, Y))
    (lanes / "SIGNED-VERIFIED.tsv").write_text("# seeded\nKV\ta\t%s\tyes\t0\tPASS\ta\n" % X)
    (lanes / "SHORT-SCAN.tsv").write_text("%s\t0\tseeded\n" % X)
    cache = tmp_path / "c.json"
    cache.write_text(json.dumps(CACHE))
    held = item("a", record="ra", odb_sha256=Y)
    signed = dict(die="qwen_kvsys", element="a", source="INDEX", routed_evidence=False, record="", odb_sha256=Z, signed_off=True)
    S.write([held, signed], cache, tmp_path, "t1")
    capsys.readouterr()
    rows = S.write([held, signed], cache, tmp_path, "t2")
    a, err = by_unit(rows)["a"], capsys.readouterr().err
    assert a["odb_sha256"] == X and a["record"] == ""                                      # the published row carries the verified database, blank record (the w515 row)
    assert "LEFT THE CANDIDATES" not in err and "LEFT THE CANDIDATES" not in (lanes / "PUBLISHED-COUNT.txt").read_text()

def test_a_lanes_ledger_is_not_swap_evidence(tmp_path):
    """follow-up of #327 nit: DIE-BOUND.tsv (a ledger by another name) was accepted as the cited evidence"""
    import swap_allowed
    import pytest
    r2 = "2" * 64
    idx = _index(tmp_path, [("qwen_kvsys", "a", r2)])
    ev = _ev(tmp_path)
    (ev / "lanes" / "DIE-BOUND.tsv").write_text("# a ledger\n")
    with pytest.raises(ValueError, match="is not evidence"):
        swap_allowed.append(tmp_path / "w" / "lanes", "KV", "a", r2, "gate PASS lanes/DIE-BOUND.tsv ok", index=idx, coord=ev)


def test_the_evidence_allow_list_and_a_real_file_outside_the_tree(tmp_path):
    """follow-up (COORD review of #340): allow-list lanes/evidence/ and lanes/posts/ instead of denying two-part paths; a byte copy of a ledger under evidence/, lanes/sub/X
    and ./DIE-BOUND.tsv at the coord root are refused; a REAL file above the tree is refused as outside (kills the swap_allowed path-escape mutant directly)"""
    import swap_allowed
    import pytest
    r2 = "2" * 64
    idx = _index(tmp_path, [("qwen_kvsys", "a", r2)])
    root = tmp_path / "coord"
    for d in ("lanes/evidence/X", "lanes/posts", "lanes/sub", "other"):
        (root / d).mkdir(parents=True)
    (root / "lanes" / "DIE-BOUND.tsv").write_text("# a ledger\nKV\tu\tdb\n")
    (root / "lanes/evidence/X/copy.txt").write_bytes((root / "lanes" / "DIE-BOUND.tsv").read_bytes())       # a byte copy of the ledger under evidence/
    (root / "lanes/sub/f.txt").write_text("not under evidence\n")
    (root / "other/f.txt").write_text("not under lanes\n")
    (root / "DIE-BOUND.tsv").write_text("root ledger\n")
    (root / "lanes/evidence/X/ok.txt").write_text("real evidence\n")
    (root / "lanes/posts/ok.md").write_text("a post\n")
    (tmp_path / "above.txt").write_text("a real file above the coord tree\n")
    for cite, why in (("lanes/evidence/X/copy.txt", "byte copy of the ledger"), ("lanes/sub/f.txt", "must live under lanes/evidence/ or lanes/posts/"),
                      ("other/f.txt", "must live under"), ("./DIE-BOUND.tsv", "must live under"), ("lanes/DIE-BOUND.tsv", "must live under"),
                      ("../above.txt", "outside the coord tree")):                                           # a REAL file above the tree
        with pytest.raises(ValueError, match=why):
            swap_allowed.append(tmp_path / "w" / "lanes", "KV", "a", r2, "gate PASS %s ok" % cite, index=idx, coord=root)
    for cite in ("lanes/evidence/X/ok.txt", "lanes/posts/ok.md"):
        row, _ = swap_allowed.append(tmp_path / "w" / "lanes", "KV", "a", r2, "gate PASS %s ok" % cite, index=idx, coord=root, write=False)
        assert row.split("\t")[-1] == cite



def test_first_count_requests_scan_and_retries_until_result(tmp_path):
    lanes = seed_required_ledgers(tmp_path)
    cache = tmp_path / "c.json"
    cache.write_text(json.dumps(CACHE))
    db = "b" * 64
    items = [item("b", record="a" * 64, odb_sha256=db)]

    def publish():
        rows = S.write(items, cache, tmp_path, "now")
        assert by_unit(rows)["b"]["stage1"] == "yes"
        return (lanes / "PIN-SCAN-WANTED.tsv").read_text().splitlines()[1:]

    expected = ["qwen_kvsys\tb\t" + db]
    assert publish() == expected
    assert publish() == expected
    directory = lanes / T.PIN_SWEEP
    directory.mkdir(parents=True)
    result = directory / (db + ".json")
    result.write_text('{"shorts":0}')
    assert publish() == expected  # scanner did not inspect pins
    result.write_text('{"shorts":0,"pin_shapes":11}')
    assert publish() == []


def test_scan_requests_follow_counted_odb_and_keep_gate_requests():
    def row(unit, sha, die="HEAD", stage="yes"):
        return dict(die=die, unit=unit, odb_sha256=sha, stage1=stage)

    old, new, held, failed = [c * 64 for c in "abcd"]
    items = [dict(die="s81", element="hold", odb_sha256=held, reason=T.NO_PIN_PAIR)]
    rows = [row("swap", new), row("alias", new), row("shared", held),
            row("bad", failed), row("parked", "e" * 64, "HBM"), row("missing", ""),
            row("invalid", "xyz"), row("pending", "f" * 64, stage="no")]
    assert S.publish_scan_requests(items, rows, {old: 0, failed: 1}) == [
        ("s81", "hold", held), ("s81_head", "swap", new)]


# NOTREAL-GATE 12-22 (second line): a database lanes/NOTREAL-MASTER.tsv names is neither stage-1 evidence nor a signed export
NR_SHA = "e" * 64


def _nr_tsv(tmp_path, sha=NR_SHA):
    p = tmp_path / "NOTREAL-MASTER.tsv"
    p.write_text("# time\thost\todb\tsha\twhy\n2026-12-22T00:00:00Z\th1\t/k/6_final.odb\t%s\tNOTREAL-MASTER OT_NOTREAL_X\n" % sha)
    return p


def test_notreal_dbs_reads_the_sha_column_and_a_missing_file_is_empty(tmp_path):
    assert S.notreal_dbs(_nr_tsv(tmp_path)) == {NR_SHA} and S.notreal_dbs(tmp_path / "nope.tsv") == frozenset()


def test_a_notreal_database_gets_no_stage1_and_no_signed_from_an_index_row(tmp_path):
    plan = {S.DIES[0][0]: {"u": dict(names=["u"], signed=False, composed=False, unmatched=False, kind="type")}}
    c = dict(die=S.DIES[0][0], element="u", record="a" * 64, odb_sha256=NR_SHA, routed=True, routed_evidence=True, signed_off="yes", source="INDEX")
    S.plan_units, keep = (lambda cache: plan), S.plan_units
    try:
        assert S.tally([c], {})[0]["stage1"] == "yes"                                     # control: the same row counts without the file
        assert S.tally([c], {}, notreal=S.notreal_dbs(_nr_tsv(tmp_path)))[0]["stage1"] == "no"
        assert S.tally([c], {}, notreal=S.notreal_dbs(_nr_tsv(tmp_path, "f" * 64)))[0]["stage1"] == "yes"   # another database is unaffected
    finally:
        S.plan_units = keep


def test_the_counters_own_signed_record_on_a_notreal_database_is_not_signed(monkeypatch, tmp_path):
    die = S.DIES[0][0]
    monkeypatch.setattr(S, "plan_units", lambda cache: {die: {"u": dict(names=["u"], signed=True, composed=False, unmatched=False, kind="type")}})
    cache = _counter(NR_SHA, die=die, unit="u")
    ctl = S.tally([], cache)[0]
    assert (ctl["signed"], ctl["stage1"], ctl["basis"]) == ("yes", "yes", "SIGNOFF")           # control: signed, stage 1 by SIGNOFF without the file
    r = S.tally([], cache, notreal=S.notreal_dbs(_nr_tsv(tmp_path)))[0]
    assert (r["signed"], r["stage1"], r["basis"]) == ("no", "no", "")                          # COORD 12-22: stage1=no, not yes/SIGNOFF
    o = S.tally([], cache, notreal=S.notreal_dbs(_nr_tsv(tmp_path, "f" * 64)))[0]               # another database listed: this one still counts
    assert (o["signed"], o["stage1"], o["basis"]) == ("yes", "yes", "SIGNOFF")


def test_write_passes_the_file_to_the_tally(tmp_path, monkeypatch):
    seed_required_ledgers(tmp_path)
    (tmp_path / "lanes" / "NOTREAL-MASTER.tsv").write_text(_nr_tsv(tmp_path).read_text())
    seen = {}
    real = S.tally
    monkeypatch.setattr(S, "tally", lambda *a, **k: seen.update(nr=k.get("notreal")) or real(*a, **k))
    cache = tmp_path / "c.json"; cache.write_text(json.dumps(CACHE))
    S.write([], cache, tmp_path, "now")
    assert seen["nr"] == {NR_SHA}
    assert "NOTREAL-MASTER.tsv" in S.PUBLISH_INPUTS


def test_defect_marks_go_through_the_real_publish_path_and_change_no_count(tmp_path):
    """COORD 12-25: 24 routed kv3_pc types stay at stage 1 with a visible total; the mark may move no number and stays out of the signed count only through SIGNED-EXCLUDE"""
    src = "x:/ECTLK/q3__302.4x172.8/signoff.json"
    text = "LOGIC DEFECT, REBUILD REQUIRED (pipeline stages of the four cores differ)"
    out = {}
    for name, mark in (("before", ""), ("after", text), ("second", "port-fed hold open | " + text), ("mention", "no LOGIC DEFECT, REBUILD REQUIRED here")):
        lanes = tmp_path / name / "lanes"
        lanes.mkdir(parents=True)
        if mark:
            (lanes / "DIE-OBLIGATION.tsv").write_text("KV\td\t%s\n" % mark)
        rows, lanes = _publish(tmp_path / name, [item("mod_d", src=src)])
        text_out = (lanes / "PUBLISHED-COUNT.txt").read_text()
        out[name] = ([ln for ln in text_out.splitlines() if ln.startswith(("SIGNED OFF", "ROUTED, stage 1"))], [ln for ln in text_out.splitlines() if ln.startswith("MEASURED DEFECT MARKS")])
        assert by_unit(rows)["d"]["stage1"] == "yes"
    assert out["before"][0] and all(v[0] == out["before"][0] for v in out.values())
    assert out["before"][1] == [] and out["mention"][1] == []
    lines = next((tmp_path / "after").rglob("PUBLISHED-COUNT.txt")).read_text().splitlines()
    at = next(i for i, ln in enumerate(lines) if ln.startswith("ROUTED, stage 1"))
    assert lines[at + 1].startswith("MEASURED DEFECT MARKS")      # directly below the routed number, so nobody reads it as finished
    for name in ("after", "second"):
        assert out[name][1] == ["MEASURED DEFECT MARKS (counted at stage 1, report only, no count change): LOGIC DEFECT, REBUILD REQUIRED: 1 counted routed units (KV 1), of them signed 0"]


def test_total_note_goes_through_the_real_publish_path_and_changes_no_count(tmp_path):
    """COORD 12-26: a question about the plan total stands under the routed number; without the file, or with comments only, the text is as before"""
    src = "x:/ECTLK/q3__302.4x172.8/signoff.json"
    out = {}
    for name, note in (("absent", None), ("comment", b"# nothing open\n\n"), ("note", b"# why\n166 S81 street stations are not in this total;\tstatus being clarified\n"), ("broken", b"\xff\xfe")):
        lanes = tmp_path / name / "lanes"
        lanes.mkdir(parents=True)
        if note is not None:
            (lanes / S.TOTAL_NOTES).write_bytes(note)
        _, lanes = _publish(tmp_path / name, [item("mod_d", src=src)])
        out[name] = (lanes / "PUBLISHED-COUNT.txt").read_text().splitlines()
    numbers = {n: [ln for ln in v if ln.startswith(("HEADLINE", "SIGNED OFF", "ROUTED, stage 1", "routing\t", "timing\t"))] for n, v in out.items()}
    assert len(numbers["absent"]) == 5 and all(v == numbers["absent"] for v in numbers.values())
    noted = {n: [ln for ln in v if ln.startswith("NOTE ON THE TOTAL")] for n, v in out.items()}
    assert noted["absent"] == noted["comment"] == []
    assert noted["note"] == ["NOTE ON THE TOTAL: 166 S81 street stations are not in this total; status being clarified"]
    assert noted["broken"] == ["NOTE ON THE TOTAL: COUNT-TOTAL-NOTES.txt could not be read (UnicodeDecodeError)"]
    rows = [dict(die="S81", stage1="yes"), dict(die="QC", stage1="no"), dict(die="HBM", stage1="yes")]
    (tmp_path / S.TOTAL_NOTES).write_text("incl. 166 stations: {routed} of {units+166}; list {units}; {other}\n")
    assert S.total_notes(tmp_path, rows) == "NOTE ON THE TOTAL: incl. 166 stations: 1 of 168; list 2; {other}\n"      # HBM is parked: in neither number
    at = next(i for i, ln in enumerate(out["note"]) if ln.startswith("ROUTED, stage 1"))
    assert out["note"][at + 1] == noted["note"][0]


def test_defect_line_counts_split_word_columns_apart_and_only_routed_ones():
    mark = "SPLIT INPUT WORD IN T29.1: parts of one x word arrive at different clocks"
    row = lambda u, s1, m: dict(die="S81", unit=u, stage1=s1, signed="no", die_obligation=m)
    rows = [row("a", "yes", mark), row("b", "yes", "old text; " + mark), row("c", "no", mark), row("d", "yes", "LOGIC DEFECT, REBUILD REQUIRED (x)"), row("e", "yes", "")]
    line = S.defect_line(rows)
    assert "SPLIT INPUT WORD IN T29.1: 2 counted routed units (S81 2), of them signed 0" in line
    assert "LOGIC DEFECT, REBUILD REQUIRED: 1 counted routed units (S81 1)" in line
    assert S.defect_line([row("e", "yes", "")]) == ""
