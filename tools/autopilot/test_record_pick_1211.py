"""EXPORT-GATE 12-11 (COORD question): which record the tally cites for a unit.  (1) a hold row holds every 'record <hex>' its text names unless the id
follows a replacement phrase (merged_drc_gate.held_text): the dsdv_svc_sx_hrow hold named the stage-1 record e74b36e1 after 'record' and so held the very
record it points to; (2) DIE-BOUND pins the cited database: a bound database that has an item (signed, even without routed evidence) wins over any other."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import merged_drc_gate as MG
import stage1_tally as S

B78, E74 = "b78f8e87a3c2", "e74b36e142026b71"
OLD = "KNOWN-DEFECT[C-STAGE1-EVIDENCE-MISSING]: S81 x record %s has no short_scan; same database 1d90495c546d is the db of RECORD-BOOKING stage-1 record %s (ROUTED), which stays the stage-1 evidence" % (B78, E74)
NEW = "KNOWN-DEFECT[C-STAGE1-EVIDENCE-MISSING]: S81 x record %s has no short_scan; replaced by the stage-1 record %s (ROUTED, same database 1d90495c546d)" % (B78, E74)


def test_a_hold_text_that_names_the_better_record_holds_it_unless_it_says_replaced_by():
    assert MG.hold_ids(OLD)[0] == {B78, E74}                  # the trap: the pointed-to record is held with the weak one
    assert MG.hold_ids(NEW)[0] == {B78}                       # the wording the existing replacement rule understands


CACHE = {"plans": {"p": {"die": "qwen_kvsys", "plan_types": {"a": None}, "signed_types": {"a": []}, "abutment_credited": {}, "designs": {}, "signed_designs": {}}}}


def it(rec, sha, routed, signed=False, **kw):
    return dict(dict(die="qwen_kvsys", element="a", source="INDEX", routed_evidence=routed, signed_off=signed, record=rec * 64 if len(rec) == 1 else rec,
                     odb_sha256=sha * 64, plan="current", reason="", routed_timing_evidence="False", routed_drc_evidence=routed), **kw)


def test_die_bound_database_selects_the_cited_record_even_for_a_newer_unrouted_signed_one():
    old, new = it("a", "1", "True", "True"), it("b", "2", "False", "True")
    pick = lambda bound: S.tally([old, new], CACHE, bound={("KV", "a"): bound * 64} if bound else None)[0]["record"][:1]
    assert pick("1") == "a"
    assert pick("2") == "b"                                   # DIE-BOUND repointed to the new database: its record is cited
    assert pick(None) == "a"                                  # unbound: routed evidence first, then the lowest record id (not newest)


def test_a_held_record_is_never_cited_while_an_unheld_one_exists():
    held = (set(), {"2" * 12})
    rows = S.tally([it("a", "1", "True", "True"), it("b", "2", "True")], CACHE, held=held, bound={("KV", "a"): "2" * 64})
    assert rows[0]["record"][:1] == "a"


def test_r49_21_equal_evidence_picks_the_newest_record_then_the_lowest_id():
    # replaces the documented gap above: evidence first (timing, DRC), then the newest `generated`, then the record id
    new_high_id = it("b", "2", "True", generated="2026-12-11T10:00:00")
    old_low_id = it("a", "1", "True", generated="2026-12-01T10:00:00")
    assert S.tally([old_low_id, new_high_id], CACHE)[0]["record"][:1] == "b"
    assert S.tally([new_high_id, old_low_id], CACHE)[0]["record"][:1] == "b"
    same_time = [it("b", "2", "True", generated="2026-12-11T10:00:00"), it("a", "1", "True", generated="2026-12-11T10:00:00")]
    assert S.tally(same_time, CACHE)[0]["record"][:1] == "a"                    # equal time: the lowest id
    no_time = [it("b", "2", "True"), it("a", "1", "True")]
    assert S.tally(no_time, CACHE)[0]["record"][:1] == "a"                      # older tiers files without the column keep the old order


def test_r49_21_evidence_still_outranks_age():
    strong_old = it("a", "1", "True", generated="2026-12-01T10:00:00", routed_timing_evidence="True", routed_drc_evidence="True")
    weak_new = it("b", "2", "True", generated="2026-12-11T10:00:00", routed_timing_evidence="False", routed_drc_evidence="True")
    assert S.tally([weak_new, strong_old], CACHE)[0]["record"][:1] == "a"


def test_r49_21_legacy_listed_unit_keeps_the_old_order_until_bound(tmp_path):
    new_high_id = it("b", "2", "True", generated="2026-12-11T10:00:00")
    old_low_id = it("a", "1", "True", generated="2026-12-01T10:00:00")
    assert S.tally([old_low_id, new_high_id], CACHE, legacy_pick={("KV", "a")})[0]["record"][:1] == "a"      # listed: lowest id as before
    assert S.tally([old_low_id, new_high_id], CACHE, legacy_pick={("KV", "zzz")})[0]["record"][:1] == "b"    # not listed: newest
    # DIE-BOUND still overrides a listed unit
    assert S.tally([old_low_id, new_high_id], CACHE, bound={("KV", "a"): "2" * 64}, legacy_pick={("KV", "a")})[0]["record"][:1] == "b"


def test_r49_21_legacy_file_reader(tmp_path):
    p = tmp_path / "RECORD-PICK-LEGACY.tsv"
    p.write_text("# why\ndie\tunit\twhy\nS81\tot_x\tR49-21\nKV\tkv3_y\tR49-21\n\n")
    assert S.legacy_picks(p) == {("S81", "ot_x"), ("KV", "kv3_y")}
    assert S.legacy_picks(tmp_path / "missing.tsv") == set()
