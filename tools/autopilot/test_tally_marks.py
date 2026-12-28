"""tally_marks: layout-to-be-replaced, signed-flag database verification and equivalence-pending marks (RECORDS-HYGIENE 12-08)."""
import json
import pytest
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import stage1_tally as S
import tally_marks as M
from test_stage1_tally import seed_required_ledgers

A, B = "a" * 64, "b" * 64


def row(unit, die="QC", stage1="yes", basis="EVIDENCE", **kw):
    return dict(dict(die=die, unit=unit, stage1=stage1, basis=basis, signed="no", record="", odb_sha256="", drc_router="0.0"), **kw)


def lanes_dir(tmp_path, **files):
    for name, text in files.items():
        (tmp_path / (name.replace("_", "-") + ".tsv")).write_text(text)
    return tmp_path


def test_layout_marks_only_counted_high_and_listed_units(tmp_path):
    lanes_dir(tmp_path, PD_LINT="# c\ndie\tunit\tstage\tcounted\tdefect_class\tseverity\n"
                                "QC\ta\tx\tyes\tNARROW-CHANNEL\tHIGH\nQC\ta\tx\tyes\tLONG-DATA-LEG\tHIGH\n"
                                "QC\tb\tx\tyes\tCLUMP\tMED\nQC\tc\tx\tno\tCLUMP\tHIGH\n",
              LAYOUT_REPLACE="KV\tk\tKV outline change\nQC\tc\tNO_DIE_BAYS\n")
    rows = M.apply([row("a"), row("b"), row("c", stage1="no"), row("k#core", die="KV")], tmp_path)
    assert rows[0]["layout_replace"] == "PD-LINT HIGH: LONG-DATA-LEG,NARROW-CHANNEL"
    assert (rows[1]["layout_replace"], rows[2]["layout_replace"]) == ("", "")       # MED only / not counted
    assert rows[3]["layout_replace"] == "KV outline change"
    assert rows[0]["stage1"] == "yes"                                              # a mark removes no credit
    assert "LAYOUT TO BE REPLACED" in M.summary_lines(rows) and "2 of 3 stage 1 (S81 0, HEAD 0, QC 1, KV 1)" in M.summary_lines(rows)


def test_signed_flag_unit_is_verified_only_on_all_three_checks(tmp_path):
    lanes_dir(tmp_path, SIGNED_VERIFIED="QC\tok\t%s\tyes\t0\tPASS\tok\nQC\tshort\t%s\tyes\t2\tPASS\tshort\nQC\tpg\t%s\tyes\t0\tFAIL\tpg\n"
                                     "QC\tsib\t%s\tyes\t0\tPASS\tsib_1\n" % (A, B, B, A))
    names = ("ok", "short", "pg", "none", "sib")
    rows = M.apply([row(u, basis="SIGNOFF") for u in names], tmp_path)
    assert [r["db_verified"] for r in rows] == ["FAIL", "FAIL", "FAIL", "", "FAIL"]       # no all-layer scan yet
    (tmp_path / "SHORT-SCAN.tsv").write_text("%s\t0\tx\n%s\t0\tx\n" % (A, B))
    rows = M.apply([row(u, basis="SIGNOFF") for u in names], tmp_path)
    assert [r["db_verified"] for r in rows] == ["PASS", "FAIL", "FAIL", "", "FAIL"]       # sib: the database of another master
    assert [r["odb_sha256"] for r in rows] == [A, "", "", "", ""]
    text = M.summary_lines(rows)
    assert "database verified 0, verification FAILED 3, not verified 1" in text and "units 4 (" in text    # COORD 12-10: the verified unit is EVIDENCE now, no longer signed-flag-only


def test_equivalence_pending_without_a_proof_of_this_record_or_database(tmp_path):
    lanes_dir(tmp_path, COUNT_LEC_AUDIT="die\titem\trecord_id\texport_path\tlec_status\nq\tx\t%s\tp\tEQUIVALENT\n" % ("1" * 12),
              LEC_EVIDENCE="%s\tEQUIVALENT\n%s\tNOT_EQUIVALENT\n%s\tEQUIVALENT\n" % (A, B, B),
              EQUIV_PENDING_ADDITIONS="KV\tkv3_hub_Wi\tregister stages\tKV-DISPATCH\n")
    rows = M.apply([row("rec", record="1" * 64), row("db", odb_sha256=A), row("neq", odb_sha256=B), row("none", record="2" * 64)], tmp_path)
    assert [r["equivalence"] for r in rows] == ["EQUIVALENT", "EQUIVALENT", "NOT-EQUIVALENT", "PENDING"]
    text = M.pending_text(rows, tmp_path, "now")
    assert "\nQC\tnone\t" in text and "\nQC\tneq\t" in text and "\nQC\tdb\t" not in text and "kv3_hub_Wi\tADDITION" in text


def test_tally_write_has_the_columns_and_the_net_line_keeps_only_unverified_signed(tmp_path):
    seed_required_ledgers(tmp_path)
    cache = tmp_path / "c.json"
    cache.write_text(json.dumps({"plans": {"p": {"die": "qwen_kvsys", "plan_types": {"a": None, "b": None}, "signed_types": {"a": [], "b": []}}}}))
    (tmp_path / "lanes" / "SIGNED-VERIFIED.tsv").write_text("KV\ta\t%s\tyes\t0\tPASS\ta\n" % A)
    (tmp_path / "lanes" / "SHORT-SCAN.tsv").write_text("%s\t0\tx\n" % A)
    S.write([], cache, tmp_path, "now")
    head = (tmp_path / "lanes" / "STAGE1-TALLY.tsv").read_text().split("\n")[1].split("\t")
    assert head[:5] == ["die", "unit", "kind", "stage1", "basis"] and head[-len(M.COLS) - 2:-2] == list(M.COLS) and head[-2:] == ["signed_record", "signed_record_note"]
    summary = (tmp_path / "lanes" / "STAGE1-SUMMARY.txt").read_text()
    assert "NET stage 1 (active four): 1 = 2 - 0 old-stack - 1 signed-flag-only unverified" in summary and "includes 1 signed-flag units" not in summary   # COORD 12-10: a verified signed-flag unit is EVIDENCE
    assert "EQUIVALENCE PENDING" in summary and (tmp_path / "lanes" / "EQUIVALENCE-PENDING.tsv").read_text()


def test_a_row_cites_the_unheld_record_not_the_held_one(tmp_path):       # 12-08: qfd_tile_nk_a0c
    cache = {"plans": {"p": {"die": "qwen_kvsys", "plan_types": {"a": None, "b": None}, "signed_types": {"a": []}}}}
    held_rec, good_rec = "1" * 64, "2" * 64
    items = [dict(die="qwen_kvsys", element="a", source="INDEX", routed_evidence=True, signed_off=False, record=held_rec, odb_sha256=A),
             dict(die="qwen_kvsys", element="a", source="INDEX", routed_evidence=False, signed_off=True, record=good_rec, odb_sha256=B),
             dict(die="qwen_kvsys", element="b", source="INDEX", routed_evidence=True, record=held_rec, odb_sha256=A)]
    rows = {r["unit"]: r for r in S.tally(items, cache, held=({held_rec[:12]}, set()))}
    # owner 12-10's export_only() bug (fixed here) had flipped this expectation to S.EVIDENCE: item2 (signed_off, no routed
    # evidence, no reason) was wrongly waived in by export_only's old 3-string denylist; the real, intended basis is SIGNOFF
    # (the unheld signed export shows no short scan + power of its own -- see tally()'s comment two lines above this test's call).
    assert (rows["a"]["record"], rows["a"]["odb_sha256"], rows["a"]["basis"], rows["a"]["outline"]) == (good_rec, B, S.SIGNOFF, "")
    items[1].update(short_scan="PASS", power="POWERED")
    assert {r["unit"]: r for r in S.tally(items, cache, held=({held_rec[:12]}, set()))}["a"]["basis"] == S.EVIDENCE
    assert rows["b"]["outline"] == "CITES-HELD-RECORD"                   # nothing else to cite: said, not hidden


def test_a_pin_short_hold_leaves_the_routed_tier_without_a_sidecar_row(tmp_path):      # 12-08: CFG7 open clock
    import routed_tier as T
    seed_required_ledgers(tmp_path)
    (tmp_path / "lanes" / "COUNT-DO-NOT-COUNT.tsv").write_text(
        "db:%s/\tHOLD\tKNOWN-DEFECT[C-ROUTE-DRC-REAL]: PIN-SHORT: x: ODB %s open clock\td\n" % (A[:12], A))
    held = T.known_short_ids(tmp_path)
    res = dict(record="r" * 64, odb_sha256=A, routed=True, routed_drc=True, routed_timing=True, signed_off=False, tier="ROUTED", reason="")
    T.drop_known_short(res, held, {})
    assert res["routed"] is False


def test_a_wrong_netlist_or_real_drc_hold_drops_until_a_clean_record_exists(tmp_path):      # COORD 12-08: glue, hbm idx_query
    import routed_tier as T
    seed_required_ledgers(tmp_path)
    (tmp_path / "lanes" / "COUNT-DO-NOT-COUNT.tsv").write_text(
        "db:%s/\tHOLD\tKNOWN-DEFECT[C-FUNC-PERIOD]: wrong period\td\nh:/d/\tHOLD\tKNOWN-DEFECT[C-ROUTE-DRC-REAL]: record %s real M3\td\n"
        "RECORD:%s/\tHOLD\tKNOWN-DEFECT[C-PARENT-PAIR]: evidence\td\n" % (A[:12], "3" * 12, "4" * 12))
    held = T.known_short_ids(tmp_path)
    for rid, db, routed in (("r" * 64, A, False), ("3" * 64, B, False), ("4" * 64, B, True), ("5" * 64, "c" * 64, True)):
        res = dict(record=rid, odb_sha256=db, routed=True, routed_drc=True, routed_timing=True, signed_off=False, tier="ROUTED", reason="")
        T.drop_known_short(res, held, {})
        assert res["routed"] is routed, rid[:4]


def test_path_keyed_defect_hold_drops_the_export(tmp_path):                       # 12-08: cbf_q01, hd_host_e
    import routed_tier as T
    seed_required_ledgers(tmp_path)
    (tmp_path / "lanes" / "COUNT-DO-NOT-COUNT.tsv").write_text(
        "h:/kit/signoff/\tHOLD\tKNOWN-DEFECT[C-PG-MACRO-UNPOWERED]: x\td\nINDEX:s81_head/e/\tHOLD\tKNOWN-DEFECT[C-ROUTE-DRC-AFTER-TRIM]: y\td\n"
        "h:/other/\tHOLD\tKNOWN-DEFECT[C-MERGED-DRC]: z\td\n")
    paths = T.known_hold_paths(tmp_path)
    for die, el, src, routed in (("q", "a", "AUTO h:/kit/signoff/signoff.json", False), ("s81_head", "e", "", False),
                                 ("q", "a", "h:/other/signoff.json", True), ("q", "a", "h:/kit2/signoff/signoff.json", True)):
        res = dict(die=die, element=el, src=src, routed=True, signed_off=False)
        T.drop_path_held(res, paths)
        assert res["routed"] is routed, (el, src)


def test_override_replaces_a_wrong_verdict_and_mdrc_recheck_is_marked(tmp_path):      # AUTO-CLOSE2 R24; MDRC-CORES list
    lanes_dir(tmp_path, LEC_EVIDENCE="%s\tNOT_EQUIVALENT\n%s\tNOT_EQUIVALENT\n" % (A, B),
              LEC_OVERRIDE="%s\tEQUIVALENT\trerun\n%s\tUNPROVEN\trelec\n" % (A, B))
    (tmp_path / "evidence" / "MDRC-CORES").mkdir(parents=True)
    (tmp_path / "evidence" / "MDRC-CORES" / "affected.tsv").write_text("# h\nfalse\tqwen_compute\tx_part\t%s\n" % A)
    rows = M.apply([row("x", odb_sha256=A), row("y", odb_sha256=B)], tmp_path)
    assert [r["equivalence"] for r in rows] == ["EQUIVALENT", "UNPROVEN"]
    assert [r["mdrc_recheck"] for r in rows] == ["RE-CHECK false", ""]
    assert "UNDER RE-CHECK (counted; PASS may have judged the wrong core build): 1" in M.summary_lines(rows)
    assert "\ty\t" in M.pending_text(rows, tmp_path, "now")


def test_a_routed_record_needs_a_pin_pair_check_of_its_database():                    # COORD 12-08: pre-trim QC clock-pin shorts
    import routed_tier as T
    new = lambda: dict(odb_sha256=A, hash_bound=True, routed=True, routed_evidence=True, signed_off=False, reason="")
    for rec, swept, routed in (({}, {}, False), ({}, {A: 0}, True), ({"short_scan": {"verdict": "PASS", "shorts": 0}}, {}, False),
                               ({"checks": {"short_scan": {"verdict": "PASS", "block_pin_shapes": 7}}}, {}, True)):
        res = new()
        T.drop_unswept(res, rec, swept)
        assert res["routed"] is routed, (rec, swept)
        # PR #100: a stored scan with no scanner_version is older than any current scanner, so a dropped record carrying one says "re-scan pending"
        # (no version recorded) instead of "no pin-pair scan"; a record with no scan at all still says NO_PIN_PAIR
        has_old_scan = isinstance((rec.get("checks") or {}).get("short_scan") or rec.get("short_scan"), dict)
        assert routed or res["reason"] == (T.NO_PIN_PAIR_RESCAN_NOVER if has_old_scan else T.NO_PIN_PAIR), (rec, res["reason"])
    # COUNT-CHANGES flap fix (12-15): the gate must run in the early window too -- hash_bound True, routed False, reason
    # still one of stage1_tally.EXPORT_ONLY_OK's own allowed soft labels because this record's OWN router-DRC evidence
    # simply has not landed yet (this is exactly the live state ~20 kv3_pc/kv3_pc_v1 records flapped through, 10-15x/day)
    pending = dict(odb_sha256=A, hash_bound=True, routed=False, routed_evidence=False, signed_off=False,
                   reason="router DRC count from 5_2_route.json not recorded")
    T.drop_unswept(pending, {}, {})
    assert pending["routed"] is False and pending["reason"] == T.NO_PIN_PAIR
    # and a record that never became hash-bound at all (e.g. no database sha) is still none of this gate's business
    unbound = dict(odb_sha256=A, hash_bound=False, routed=False, reason="hashless record (record names no database sha)")
    T.drop_unswept(unbound, {}, {})
    assert unbound["reason"] == "hashless record (record names no database sha)"      # untouched


def test_slot_fit_and_keepout_are_marks_on_the_cited_database_only(tmp_path):          # COORD 12-08; STACK-TOOLS
    lanes_dir(tmp_path, SLOT_CHECK="die\tunit\tdb\tverdict\taction\nQC\ta\t%s\tPIN-MOVED\tmarked only: pin moved\n" % A)
    (tmp_path / "evidence" / "LAYERS2").mkdir(parents=True)
    (tmp_path / "evidence" / "LAYERS2" / "DIE-KEEPOUT-VIOLATED.tsv").write_text("# h\n%s\ta\tdie keepout violated\t3\n%s\tb\tclean\t0\n" % (A, B))
    rows = M.apply([row("a", odb_sha256=A), row("b", odb_sha256=B), row("a", die="KV", odb_sha256=B)], tmp_path)
    assert [r["slot_fit"] for r in rows] == ["PIN-MOVED: marked only: pin moved", "", ""]
    assert [r["die_keepout"] for r in rows] == ["die keepout violated", "", ""]
    assert rows[0]["stage1"] == "yes" and "DIE KEEPOUT VIOLATED (mark only, counted): 1" in M.summary_lines(rows)


def test_a_row_cites_the_database_the_die_is_bound_to():                              # COORD 12-08: HEAD lep_pair
    cache = {"plans": {"p": {"die": "qwen_kvsys", "plan_types": {"a": None}}}}
    items = [dict(die="qwen_kvsys", element="a", source="INDEX", routed_evidence=True, record=c * 64, odb_sha256=db)
             for c, db in (("1", A), ("2", B))]
    assert S.tally(items, cache)[0]["odb_sha256"] == A
    assert S.tally(items, cache, bound={("KV", "a"): B})[0]["odb_sha256"] == B
    assert S.tally(items, cache, bound={("KV", "a"): "f" * 64})[0]["odb_sha256"] == A     # not among the records: unchanged


def test_a_measured_mismatch_never_reads_pending_again(tmp_path):                      # REVIEW-R25 B2
    lanes_dir(tmp_path, LEC_EVIDENCE="%s\tNOT_EQUIVALENT\n" % A)
    assert M.apply([row("a", odb_sha256=A)], tmp_path)[0]["equivalence"] == "NOT-EQUIVALENT"
    assert M.apply([row("a", odb_sha256="")], tmp_path)[0]["equivalence"] == "NOT-EQUIVALENT"       # cites nothing now
    (tmp_path / "LEC-UNIT.tsv").write_text("QC\ta\tEQUIVALENT\trerun log\n")
    assert M.apply([row("a")], tmp_path)[0]["equivalence"] == "EQUIVALENT"                           # only a recorded proof lifts it


def test_changes_carry_a_reason_and_old_stack_stays_remaining(tmp_path):              # REVIEW-R25 B16 B17, item 20
    lanes_dir(tmp_path, COUNT_DO_NOT_COUNT="db:%s/\tHOLD\tKNOWN-DEFECT[C-X]: broke\td\n" % A[:12], OLD_STACK="%s\tu\tx\tM11\n" % B)
    before = {("QC", "a"): dict(stage1="yes", signed="no", record="", odb_sha256=A)}
    rows = [dict(die="QC", unit="a", stage1="no", signed="no", odb_sha256="")]
    assert S.change_rows(before, rows, tmp_path, "t")[0].endswith("KNOWN-DEFECT[C-X]: broke")
    marked = M.apply([row("b", odb_sha256=B)], tmp_path)
    assert marked[0]["old_stack"] == "yes" and "OLD-STACK REROUTE OWED (counted, column old_stack): 1" in M.summary_lines(marked)
    assert S.series_line(marked, "t").split("\t")[-2] == "1"


def test_core_design_and_wrapper_block_names_are_the_unit():
    assert "m" in M._masters("m#60.48x259.2/abc") and "qfd_qc_glue_part" in M._masters("glue") and "u_1" not in M._masters("u")


def test_a_pc_record_needs_a_passing_clock_pin_check(tmp_path):                       # COORD 12-08: KV PC false clock pin
    import routed_tier as T
    (tmp_path / "PCCLK-CHECK.tsv").write_text("%s\tPASS\tx\n%s\tPASS\tx\n%s\tOPEN\tx\n" % (A, B, B))
    ok = T.pc_clock_passed(tmp_path)
    for el, db, routed in (("kv3_pc__cl1__r8", A, True), ("kv3_pc_v1__cl2", B, False), ("kv3_pc_v3", "c" * 64, False), ("kv3_pv", "c" * 64, True)):
        res = dict(element=el, odb_sha256=db, hash_bound=True, routed=True, signed_off=False)
        T.drop_pc_unchecked(res, ok)
        assert res["routed"] is routed, el
    # COUNT-CHANGES flap fix (12-15): the unchecked PC database must be refused even while the record is still pending
    # (routed=False, reason one of EXPORT_ONLY_OK's allowed soft labels) -- the actual live bug, confirmed in real time
    pending = dict(element="kv3_pc_v3", odb_sha256="c" * 64, hash_bound=True, routed=False, signed_off=False,
                   reason="router DRC count from 5_2_route.json not recorded")
    T.drop_pc_unchecked(pending, ok)
    assert pending["routed"] is False and "pcc / pcf clock pin check" in pending["reason"]


def test_die_obligation_is_a_mark(tmp_path):
    lanes_dir(tmp_path, DIE_OBLIGATION="QC\ta\tdie ties 105 straps\n")
    r = M.apply([row("a")], tmp_path)[0]
    assert r["die_obligation"] == "die ties 105 straps" and r["stage1"] == "yes"


def test_a_lost_proof_file_shows_its_own_label_and_no_mark(tmp_path):                 # COORD 12-26
    lanes_dir(tmp_path, LEC_EVIDENCE="%s\tEQUIVALENT\n%s\tEQUIVALENT\n%s\tNOT_EQUIVALENT\n" % (A, B, "c" * 64))
    (tmp_path / "EQUIV-PROOF-LOST.tsv").write_text("%s\tarchive folder empty\n%s\tx\n%s\tx\n%s\t\n" % (A, "c" * 64, "d" * 64, B))
    rows = M.apply([row("lost", odb_sha256=A), row("kept", odb_sha256=B), row("neq", odb_sha256="c" * 64), row("none", odb_sha256="d" * 64)], tmp_path)
    assert [r["equivalence"] for r in rows] == [M.PROOF_LOST, "EQUIVALENT", "NOT-EQUIVALENT", "PENDING"]
    assert not M.is_marked(rows[0]) and "\nQC\tlost\t" not in M.pending_text(rows, tmp_path, "now")


def test_a_proof_of_an_older_verified_database_is_not_the_counted_ones(tmp_path):     # COORD 12-26: sle_cland_w2104_s_s34 counted 346edbc718db, proof of 06ee51d397ee
    lanes_dir(tmp_path, LEC_EVIDENCE="%s\tEQUIVALENT\n" % A)
    (tmp_path / "SIGNED-VERIFIED.tsv").write_text("".join("QC\t%s\t%s\tyes\t0\tPASS\t%s\tarchive\n" % (u, A, u) for u in ("old", "same")))
    rows = M.apply([row("old", odb_sha256=B), row("same", odb_sha256=A)], tmp_path)
    assert [r["equivalence"] for r in rows] == ["PENDING", "EQUIVALENT"]
    (tmp_path / "LEC-EVIDENCE.tsv").write_text("%s\tNOT_EQUIVALENT\n" % A)              # an alarm of the older database is not hidden
    assert M.apply([row("old", odb_sha256=B)], tmp_path)[0]["equivalence"] == "NOT-EQUIVALENT"


def test_a_proof_of_one_database_does_not_lift_the_others(tmp_path):                  # S81-SVC 12-08: sx_hrow
    (tmp_path / "LEC-UNIT.tsv").write_text("QC\ta\tNOT-EQUIVALENT\told\nQC\ta\tEQUIVALENT\tnew build\t%s\n" % B)
    rows = M.apply([row("a", odb_sha256=A), row("a", odb_sha256=B), row("a")], tmp_path)
    assert [r["equivalence"] for r in rows] == ["NOT-EQUIVALENT", "EQUIVALENT", "NOT-EQUIVALENT"]


def test_an_outline_that_is_not_the_slot_is_refused(tmp_path):                        # COORD 12-08: S81 leaf t3 / t11
    import routed_tier as T
    (tmp_path / "SLOT-OUTLINES.tsv").write_text("S81\tleaf__t3\t1512\t1278.72\tp\nKV\thgi\t1278.72\t1520.64\tp\n")
    (tmp_path / "DB-OUTLINE.tsv").write_text("%s\t1918.08\t2039.04\tx\n%s\t1512\t1278.72\tx\n" % (A, B))
    (tmp_path / "OUTLINE-AGREED.tsv").write_text("KV\thgi\t1494.72\t1520.64\tagreed\n")
    o = T.load_outlines(tmp_path)
    for el, db, routed in (("leaf__t3", A, True), ("leaf__t3", B, True), ("leaf__t3", "c" * 64, False), ("no_slot", A, True)):
        res = dict(die="s81", element=el, odb_sha256=db, routed=True, signed_off=False)
        T.drop_wrong_outline(res, {}, o)
        assert res["routed"] is routed, (el, db[:1])
    assert T.outline_verdict(o, "KV", "hgi_v1", "d" * 64, [1494.72, 1520.64]) == ""
    rows = M.apply([row("leaf__t3", die="S81", odb_sha256=A)], tmp_path)
    assert rows[0]["stage1"] == "yes" and rows[0]["slot_fit"].startswith("OUTLINE-OWED: plan row owed: record 1918.08x2039.04 vs plan 1512x1278.72")
    assert "plan row owed" in rows[0]["die_obligation"] and not rows[0].get("blocker")           # OWNER 12-13: counted, marked, still owed


def test_a_die_lane_keepout_finding_marks_the_database(tmp_path):                     # COORD 12-08: HEAD hd_tile
    (tmp_path / "DIE-KEEPOUT-EXTRA.tsv").write_text("%s\thd_tile\tblock metal in reserved die clock spots\n" % A)
    assert M.keepout(tmp_path) == {A: "block metal in reserved die clock spots"}


def test_parameters_default_is_a_mark_and_listed(tmp_path):                           # COORD 12-08 KV pair image
    lanes_dir(tmp_path, PARAM_DEFAULT="QC\ta\tEX_ADD at its default\n")
    rows = M.apply([row("a"), row("b")], tmp_path)
    assert rows[0]["param_default"] == "EX_ADD at its default" and rows[1]["param_default"] == "" and rows[0]["stage1"] == "yes"
    assert "PARAMETERS DEFAULT, PENDING PAIR IMAGE (routed, never signed until rebuilt; column param_default): 1 (QC/a)" in M.summary_lines(rows)


def test_a_unit_level_keepout_row_marks_whichever_database_is_cited(tmp_path):         # COORD 12-09: hd_serdes, hd_spn
    (tmp_path / "DIE-KEEPOUT-EXTRA.tsv").write_text("QC\ta\tspots occupied\n")
    rows = M.apply([row("a", odb_sha256=A), row("a", odb_sha256=B), row("b")], tmp_path)
    assert [r["die_keepout"] for r in rows] == ["spots occupied", "spots occupied", ""]


def test_a_core_wrapper_block_name_hc_unit_is_the_unit(tmp_path):                      # 12-09: qkd_ectlk_q0 hc_...__216x172_8
    (tmp_path / "SHORT-SCAN.tsv").write_text("%s\t0\tx\n" % A)
    (tmp_path / "SIGNED-VERIFIED.tsv").write_text("KV\tqkd_q0\t%s\tyes\t0\tPASS\thc_qkd_q0__216x172_8\tn\nKV\tqkd_q1\t%s\tyes\t0\tPASS\thc_qkd_q0__216x172_8\tn\n" % (A, A))
    v = M.verified(tmp_path)
    assert v[("KV", "qkd_q0")][1] == "PASS" and v[("KV", "qkd_q1")][1] == "FAIL"


def test_a_merged_deck_note_marks_the_unit(tmp_path):                                   # R30 12-09: columns without a deck result
    (tmp_path / "MDRC-MARK.tsv").write_text("S81\tcol\tmerged deck not run\n")
    assert M.rechecks(tmp_path)[("S81", "col")] == "merged deck not run"


def test_every_column_without_a_deck_pass_is_marked_and_a_fail_is_held(tmp_path):     # R31 12-09: rule, not list
    import routed_tier as T
    (tmp_path / "COLUMN-DECK.tsv").write_text("%s\tPASS\tx\n%s\tOPEN\tpin\n" % (A, B))
    rows = M.apply([row("col_a", die="S81", odb_sha256=A), row("col_b", die="S81", odb_sha256=B), row("col_c", die="S81", odb_sha256="c" * 64), row("a", die="QC")], tmp_path)
    assert [r["mdrc_recheck"] for r in rows] == ["", "merged deck not run", "merged deck not run", ""]
    res = dict(die="s81", element="col_b", odb_sha256=B, hash_bound=True, routed=True, signed_off=False)
    T.drop_deck_failed(res, T.column_deck_failed(tmp_path))
    assert res["routed"] is False and "C-ROUTE-DRC-REAL" in res["reason"]
    # COUNT-CHANGES-flap-class fix (12-15): drop_deck_failed had the identical blind spot -- its reason text is NOT one
    # of stage1_tally.EXPORT_ONLY_OK's allowed soft labels, so skipping it while pending let a deck-FAIL database slip
    # through export_only() under an unrelated allowed label.  Must still catch it with routed already False (pending).
    pending = dict(die="s81", element="col_b", odb_sha256=B, hash_bound=True, routed=False, signed_off=False,
                   reason="router DRC count from 5_2_route.json not recorded")
    T.drop_deck_failed(pending, T.column_deck_failed(tmp_path))
    assert pending["routed"] is False and "C-ROUTE-DRC-REAL" in pending["reason"]
    # and a record that was never hash-bound stays out of this gate's business, same as the other two
    unbound = dict(die="s81", element="col_b", odb_sha256=B, hash_bound=False, routed=False, reason="hashless record")
    T.drop_deck_failed(unbound, T.column_deck_failed(tmp_path))
    assert unbound["reason"] == "hashless record"


def test_router_drc_above_zero_is_a_mark(tmp_path):                                      # R31 12-09
    rows = M.apply([row("a", drc_router="3.0"), row("b", drc_router="0.0"), row("c", drc_router="")], tmp_path)
    assert [r["router_drc"] for r in rows] == ["router DRC 3", "", ""]
    assert "ROUTER DRC > 0" in M.summary_lines(rows) and "QC/a 3" in M.summary_lines(rows)


def test_recheck_clears_on_an_approved_pass_and_the_summary_counts_signed_without_a_mark(tmp_path):   # R32 12-09
    (tmp_path / "MDRC-RECHECK-PASS.tsv").write_text("%s\tPASS\tMDRC-CORES\n" % A)
    (tmp_path / "evidence" / "MDRC-CORES").mkdir(parents=True)
    (tmp_path / "evidence" / "MDRC-CORES" / "affected.tsv").write_text("false\tQC\ta\t%s\t2026-12-08\tx\nfalse\tQC\tb\t%s\t2026-12-08\tx\n" % (A, B))
    rows = M.apply([row("a", odb_sha256=A, signed="yes"), row("b", odb_sha256=B, signed="yes"), row("c", signed="yes")], tmp_path)
    assert [r["mdrc_recheck"] for r in rows] == ["", "RE-CHECK false", ""]
    assert "SIGNED, NO MARK: 2 of 3 signed carry no mark" in M.summary_lines(rows)


def test_a_fresh_drc_count_replaces_the_route_step_count_in_the_mark(tmp_path):         # COORD 12-09: hd_lep0N 1,486 vs 49
    (tmp_path / "DRC-FRESH.tsv").write_text("QC\ta\tfresh check_drc 1486 (route-step count 49)\n")
    rows = M.apply([row("a", drc_router="0.0"), row("b", drc_router="2.0")], tmp_path)
    assert rows[0]["router_drc"].startswith("fresh check_drc 1486") and rows[1]["router_drc"] == "router DRC 2"
    assert "QC/a fresh check_drc 1486" in M.summary_lines(rows)


def test_marks_add_and_the_diebay_gate_refuses_a_new_unread_record(tmp_path):            # COORD 12-09
    import routed_tier as T
    (tmp_path / "DIE-KEEPOUT-EXTRA.tsv").write_text("QC\ta\tunit text\n%s\ta\tdb text\n" % A)
    rows = M.apply([row("a", odb_sha256=A)], tmp_path)
    assert rows[0]["die_keepout"] == "unit text; db text"
    (tmp_path / "DIEBAY-GATE.tsv").write_text("S81\tleaf\t%s\tnote\n" % A)
    (tmp_path / "DIEBAY-READBACK.tsv").write_text("%s\tPASS\tx\n" % ("c" * 64))
    g, p = T.diebay_gates(tmp_path)
    for sha, routed in ((A, True), (B, False), ("c" * 64, True)):
        res = dict(die="s81", element="leaf", odb_sha256=sha, routed=True, signed_off=False)
        T.drop_diebay_unread(res, g, p)
        assert res["routed"] is routed, sha[:1]


def test_drc_fail_signed_units_are_counted_apart():
    rows = [dict(die="QC", stage1="yes", signed="yes", die_obligation="DRC FAIL: 8 real markers (fresh drc_truth)"),
            dict(die="QC", stage1="yes", signed="yes", die_obligation=""),
            dict(die="KV", stage1="yes", signed="no", die_obligation="DRC FAIL: 1")]
    assert M.drc_fail_alt(rows) == (1, 1) and (M.drc_fail_line(rows)[0], M.drc_fail_line(rows)[1].split(";")[0]) == (1, "QC 1")


def test_three_number_table_per_die_and_drc_three_way():
    sha = lambda c: c * 64
    M._SWEEP.clear(); M._SWEEP.update({sha("a"): 0, sha("b"): 3})
    base = dict(stage1="yes", signed="no", die_obligation="", odb_sha256="", drc_router="0.0")
    rows = [dict(base, die="QC", signed="yes", odb_sha256=sha("a")), dict(base, die="QC", signed="yes", die_obligation="DRC FAIL: 2 real markers", odb_sha256=sha("a")),
            dict(base, die="QC", signed="yes", odb_sha256=sha("b")), dict(base, die="QC", signed="yes", odb_sha256=sha("c")),
            dict(base, die="KV"), dict(base, die="S81", signed="yes"), dict(base, die="HBM", signed="yes")]
    lines = M.three_number_table(rows).strip().split("\n")
    assert lines[1].split("\t") == ["number", "S81", "HEAD", "QC", "KV", "total"]
    assert lines[2].split("\t") == ["routing", "1", "0", "4", "1", "6"]
    assert lines[3].split("\t") == ["timing", "1", "0", "4", "0", "5"]
    assert lines[4].split("\t") == ["DRC", "1", "0", "2", "0", "3"]
    assert lines[5].split("\t") == ["DRC proven", "0", "0", "1", "0", "1"]
    assert lines[6].split("\t") == ["DRC unknown", "1", "0", "1", "0", "2"]
    assert lines[7].split("\t") == ["DRC fail", "0", "0", "2", "0", "2"]
    assert lines[8].split("\t") == ["routed under the current gate (no die-pad-hit label)", "1", "0", "4", "1", "6"]
    assert lines[9].split("\t") == ["signed with no database (db_gone)", "0", "0", "0", "0", "0"]
    M._SWEEP.clear()


def test_provisional_waiver_line_lists_only_coord_provisional_rows(tmp_path):
    (tmp_path / "SDC-PROVENANCE-WAIVER.tsv").write_text("# c\nunit\todb_sha256\towner_quote\na1\tx\towner 12-12 yes\nb1\ty\tCOORD provisional 12-13, NOT owner-accepted\n")
    out = M.provisional_waiver_line(tmp_path)
    assert "(owner decision pending" in out and ": 1 (b1)" in out and "a1" not in out
    assert M.provisional_waiver_line(tmp_path / "none") == ""


def test_one_drc_fail_set_and_db_gone_and_headline_counts():
    sha = lambda c: c * 64
    M._SWEEP.clear(); M._SWEEP.update({sha("a"): 0, sha("b"): 3})
    base = dict(stage1="yes", signed="yes", die_obligation="", odb_sha256="", drc_router="0.0")
    rows = [dict(base, die="QC", unit="q1", odb_sha256=sha("a")), dict(base, die="QC", unit="q2", odb_sha256=sha("b")),
            dict(base, die="S81", unit="u_gone", odb_sha256=sha("c")), dict(base, die="S81", unit="s2", die_obligation="DIE-PAD-HITS 5 pg")]
    assert M.drc_counts(rows) == (1, 2, 1)
    assert M.drc_fail_alt(rows) == (3, 1) and (M.drc_fail_line(rows)[0], M.drc_fail_line(rows)[1].split(";")[0]) == (1, "QC 1")      # strict total = signed - fail = the table's DRC number
    rows[2]["bytes_gone"] = "counted bytes have zero verified copies: x"
    assert [r["unit"] for r in rows if M.db_gone(r)] == ["u_gone"] and len(M.current_gate_routed(rows)) == 3
    M._SWEEP.clear()

def test_set_sweep_reads_the_s81_results_file(tmp_path):         # R58 item 4
    ev = tmp_path / "evidence"; (ev / "SIGNED-DRC-SWEEP2").mkdir(parents=True)
    (ev / "SIGNED-DRC-SWEEP2" / "results.tsv").write_text("a\t" + "a" * 64 + "\tOK\t0\n")
    (ev / "S81-DRC-SWEEP-RESULTS.tsv").write_text("unit\tsha256\tstatus\treal\nu1\t" + "b" * 64 + "\tOK\t4\nu2\t" + "c" * 64 + "\tFAILED\t0\n")
    (ev / "S81-SIGNED-DB-GONE-30.tsv").write_text("unit\tsha256\treason\nu_gone\t" + "d" * 64 + "\tx\n")
    assert M.set_sweep(tmp_path) == 2 and M._SWEEP["b" * 64] == 4 and "c" * 64 not in M._SWEEP     # only status OK rows
    M._SWEEP.clear()


def test_set_sweep_reads_the_s81_lane_mirror_and_fam_record_results(tmp_path):
    ev = tmp_path / "evidence"
    sweep = ev / "SIGNED-DRC-SWEEP2"
    sweep.mkdir(parents=True)
    a, b, c, d, e = [ch * 64 for ch in "abcde"]
    (sweep / "results-s81-other-lane.tsv").write_text(f"# mirror\nu1\t{a}\tOK\t0\nu4\t{d}\tOK\t0\n")
    (sweep / "results.tsv").write_text(f"u4\t{d}\tOK\t1\n")
    fam = ev / "S81-FAM-RECORD-DRC-RESULTS.tsv"
    fam.write_text(f"u2\t{b}\tOK\t3\nu3\t{c}\tOK\t0\nu4\t{d}\tOK\t0\nu5\t{e}\tFAILED\t0\n")
    rows = [row("changed-name", die="S81", signed="yes", odb_sha256=sha) for sha in (a, b, c, d, e)]
    assert M.set_sweep(tmp_path, rows) == 2
    assert [M.drc_state(r) for r in rows] == ["proven", "unknown", "unknown", "fail", "unknown"]
    assert [bool(r["fam_drc"]) for r in rows] == [False, True, True, True, False]
    assert "UNJUDGED candidates=3" in rows[1]["fam_drc"]
    assert "UNJUDGED candidates=0" in rows[2]["fam_drc"]
    assert "FAM-RECORD-DRC UNJUDGED (advisory only)\t3\t0\t0\t0\t3" in M.three_number_table(rows)
    fam.unlink()
    M.set_sweep(tmp_path, rows)
    assert not any(r["fam_drc"] for r in rows)
    M._SWEEP.clear()


def test_unjudged_fam_zero_is_labelled_in_published_tally(tmp_path):
    from test_stage1_tally import _publish, item
    sha = "5" * 64
    ev = tmp_path / "lanes/evidence"
    ev.mkdir(parents=True)
    (ev / "S81-FAM-RECORD-DRC-RESULTS.tsv").write_text(f"a\t{sha}\tOK\t0\n")
    rows, lanes = _publish(tmp_path, [item("a", odb_sha256=sha)])
    assert M.drc_counts(rows) == (0, 1, 0)
    assert "UNJUDGED candidates=0" in (lanes / "STAGE1-TALLY.tsv").read_text()
    assert "FAM-RECORD-DRC UNJUDGED on 1 routed" in (lanes / "PUBLISHED-COUNT.txt").read_text()


SYN = "e" * 64                                   # a synthetic unit with zero verified copies in the census
COLL = "58a9891160cc238b5f8d699a294494899277c63e2f73b47996da5efe08ff3a6a"
CEN = "2026-12-18\tfleet+rtx-pro+AGIdock all path forms+zst, size then sha256\t0"
HEAD6 = "die\tunit\tsha256\treason\tcensus_date\tmethod\tverified_copies\n"


def _gone_file(tmp_path, *lines):
    ev = tmp_path / "evidence"
    ev.mkdir(exist_ok=True)
    (ev / "COUNTED-BYTES-GONE.tsv").write_text(HEAD6 + "".join(lines))


def test_zero_copy_census_row_is_a_mark_bound_to_the_sha_and_no_count_change(tmp_path):
    """12-18: only a sha with ZERO verified copies in the by-bytes census marks (none exist today); coll_ft has bytes after all"""
    _gone_file(tmp_path, "QC\tsynthetic_gone_unit\t%s\tzero verified copies\t%s\n" % (SYN, CEN))
    rows = M.apply([row("synthetic_gone_unit", odb_sha256=SYN, signed="yes"), row("coll_ft__cla4a25d77", odb_sha256=COLL, signed="yes"),
                    row("synthetic_gone_unit", die="KV", odb_sha256=SYN)], tmp_path)
    assert rows[0]["bytes_gone"] == "counted bytes have zero verified copies: zero verified copies [census 2026-12-18, fleet+rtx-pro+AGIdock all path forms+zst, size then sha256]"
    assert rows[1]["bytes_gone"] == "" and rows[2]["bytes_gone"] == ""                    # absent from the census = not checked, never gone; other die: no mark
    assert [(r["stage1"], r["signed"]) for r in rows[:2]] == [("yes", "yes")] * 2           # counted and signed stay
    assert ("counted-bytes-not-found", rows[0]["bytes_gone"]) in M.mark_classes(rows[0])
    assert M.class_fix("counted-bytes-not-found") != M.UNCLASSIFIED and "bytes_gone" in M.MARK_COLS
    assert M.db_gone(rows[0]) and not M.db_gone(rows[1])


def test_a_replacement_database_unmarks_the_unit_by_itself(tmp_path):
    _gone_file(tmp_path, "QC\tx\t%s\tzero verified copies\t%s\n" % (SYN, CEN))
    rows = M.apply([row("x", odb_sha256="c" * 64, signed="yes")], tmp_path)                   # re-routed: new counted sha
    assert rows[0]["bytes_gone"] == "" and not M.db_gone(rows[0])


def test_the_legacy_s81_list_is_no_longer_read(tmp_path):
    """12-18 census: all 30 rows of S81-SIGNED-DB-GONE-30.tsv have 2-41 verified copies (the old lookup checked only the __ax_ path)"""
    ev = tmp_path / "evidence"; ev.mkdir()
    (ev / "S81-SIGNED-DB-GONE-30.tsv").write_text("unit\tsha256\treason\nu_gone\t%s\tno signed-store record\n" % B)
    rows = M.apply([row("u_gone", die="S81", odb_sha256=B, signed="yes")], tmp_path)
    assert rows[0]["bytes_gone"] == "" and not M.db_gone(rows[0]) and M.bytes_gone_read(tmp_path) == {}
    assert not M.db_gone(rows[0]) and not hasattr(M, "_GONE") and not hasattr(M, "set_dbgone")      # the dead path is gone, not just empty


def test_a_stale_sha_row_after_the_counted_sha_row_does_not_clear_the_mark(tmp_path):
    """#183 review hole: the loader kept only the LAST row per (die, unit), so a later row with an old sha silently cleared the mark"""
    _gone_file(tmp_path, "QC\tu\t%s\tcounted sha row\t%s\nQC\tu\t%s\tolder database\t%s\n" % (COLL, CEN, SYN, CEN))
    r = M.apply([row("u", odb_sha256=COLL, signed="yes")], tmp_path)[0]
    assert r["bytes_gone"].startswith("counted bytes have zero verified copies: counted sha row")
    r2 = M.apply([row("u", odb_sha256=SYN, signed="yes")], tmp_path)[0]                       # and each sha binds only its own row
    assert "older database" in r2["bytes_gone"]


def test_a_row_without_census_evidence_or_with_copies_is_malformed_not_a_mark(tmp_path, capsys):
    """no census evidence = not checked, never gone; a row saying the sha HAS verified copies must never mark (#245 review: the reader trusted the row)"""
    m = "fleet+AGIdock"
    _gone_file(tmp_path, "QC\tu1\tnot-a-sha\tx\t2026-12-18\t%s\t0\n" % m, "QC\tu2\n", "QC\tu3\t%s\tupper\t2026-12-18\t%s\t0\n" % (COLL.upper(), m),
               "QC\tu4\t%s\tno census\n" % COLL, "QC\tu5\t%s\tblank date\t\t%s\t0\n" % (COLL, m), "QC\tu6\t%s\tblank method\t2026-12-18\t \t0\n" % COLL,
               "QC\tu7\t%s\tthree copies\t2026-12-18\t%s\t3\n" % (COLL, m), "QC\tu8\t%s\tcopies not a number\t2026-12-18\t%s\tzero\n" % (COLL, m),
               "QC\tu9\t%s\tblank copies\t2026-12-18\t%s\t\n" % (COLL, m), "QC\tu10\t%s\tsix columns only\t2026-12-18\t%s\n" % (COLL, m),
               "QC\tu11\t%s\t\t2026-12-18\t%s\t0\n" % (COLL, m), "QC\tu12\t%s\tone copy\t2026-12-18\t%s\t1\n" % (COLL, m), "QC\tok\t%s\tfine\t2026-12-18\t%s\t0\n" % (COLL, m))
    assert list(M.bytes_gone_read(tmp_path)) == [("QC", "ok")]
    err = capsys.readouterr().err
    assert "12 malformed row(s) skipped" in err and "COUNTED-BYTES-GONE.tsv:2" in err and "header" not in err


def test_the_writer_creates_the_file_header_only_and_never_touches_an_existing_one(tmp_path):
    assert M.ensure_bytes_gone_file(tmp_path) is True
    p = tmp_path / "evidence" / "COUNTED-BYTES-GONE.tsv"
    assert p.read_text() == HEAD6 and M.bytes_gone_read(tmp_path) == {}
    p.write_text(HEAD6 + "QC\tx\t%s\tkept\t%s\n" % (COLL, CEN))
    assert M.ensure_bytes_gone_file(tmp_path) is False and "kept" in p.read_text()


def test_a_header_only_file_with_an_old_header_gets_the_current_header_and_nothing_else_is_touched(tmp_path):
    """COORD 12-18: the hub file was created header-only with 4 columns before verified_copies existed"""
    p = tmp_path / "evidence" / "COUNTED-BYTES-GONE.tsv"
    p.parent.mkdir()
    for old in ("die\tunit\tsha256\treason\n", "die\tunit\tsha256\treason\tcensus_date\tmethod\n"):
        p.write_text(old)
        assert M.ensure_bytes_gone_file(tmp_path) is True and p.read_text() == HEAD6
        assert M.ensure_bytes_gone_file(tmp_path) is False and p.read_text() == HEAD6             # idempotent
    for keep in ("die\tunit\tsha256\treason\nQC\tx\t%s\trow\n" % COLL, "# hand edit\ndie\tunit\tsha256\treason\n", "die\tunit\tsha256\treason\n\n", ""):
        p.write_text(keep)
        assert M.ensure_bytes_gone_file(tmp_path) is False and p.read_text() == keep               # rows, comments, anything else: never touched


EXC_H = "# unit\tlayer\treason\towner\tcounted\tdie\tdb_sha12\n"
CNT = "counted at stage 1 (cited db)"


def _old_stack_file(tmp_path, *rows):
    (tmp_path / "OLD-STACK.tsv").write_text("# h\n" + "".join("%s\t%s\t%s\t%s\n" % r for r in rows))


def test_old_stack_exception_binds_to_unit_die_and_database(tmp_path):
    """COORD 12-18: an exception row excepts only its own unit (and die, and database when it names one)"""
    a, b, c = "1" * 64, "2" * 64, "3" * 64
    _old_stack_file(tmp_path, (a, "KV", "u1", "M11"), (b, "KV", "u2", "M10"), (c, "QC", "u3", "M10"))
    (tmp_path / "M10-M11-EXCEPTIONS.tsv").write_text(
        EXC_H + "u1\tM11\tr\to\t%s\tKV\t%s\n" % (CNT, "9" * 12)             # right unit and die, a DIFFERENT database: not excepted
        + "other\tM10\tr\to\t%s\tKV\t-\n" % CNT                              # another unit at the same layer and die: u2 stays marked
        + "u3\tM10\tr\to\t%s\tKV\t-\n" % CNT)                                # right unit, other die (u3 is QC): stays marked
    assert M.old_stack(tmp_path) == {a, b, c}
    (tmp_path / "M10-M11-EXCEPTIONS.tsv").write_text(EXC_H + "u1\tM11\tr\to\t%s\tKV\t%s\n" % (CNT, a[:12]) + "u2\tM10\tr\to\t%s\tkv\t-\n" % CNT + "u3\tM10\tr\to\t%s\tQC\t-\n" % CNT)
    assert M.old_stack(tmp_path) == set()


def test_a_malformed_db_sha12_is_refused_and_logged_never_a_wildcard(tmp_path, capsys):
    """#259 review HIGH: a malformed db_sha12 acted as a wildcard and excepted the unit for ANY database, including a re-route above the grant"""
    a = "ab" * 32
    _old_stack_file(tmp_path, (a, "KV", "u1", "M11"))
    for bad in ("abc", a[:11], a[:12].upper(), "zz" * 6, a[:16], "ab cd ef gh "):
        (tmp_path / "M10-M11-EXCEPTIONS.tsv").write_text(EXC_H + "u1\tM11\tr\to\t%s\tKV\t%s\n" % (CNT, bad))
        assert M.old_stack(tmp_path) == {a}, bad                                       # still marked: the row excepts nothing
        assert "1 refused row(s)" in capsys.readouterr().err
    for blank in ("-", ""):                                                            # 12-19: a blank sha is the M10 wildcard only; an M11 record needs a row bound to its database
        (tmp_path / "M10-M11-EXCEPTIONS.tsv").write_text(EXC_H + "u1\tM11\tr\to\t%s\tKV\t%s\n" % (CNT, blank))
        assert M.old_stack(tmp_path) == {a}, repr(blank)
    (tmp_path / "M10-M11-EXCEPTIONS.tsv").write_text(EXC_H + "u1\tM11\tr\to\t%s\tKV\t%s\n" % (CNT, a[:12]))     # the exact 12 hex digits = that one
    assert M.old_stack(tmp_path) == set()


def test_only_counted_exception_rows_except_and_die_dash_is_a_wildcard(tmp_path, capsys):
    """#259 review: m11_exception.py writes ARM rows ('arm (not counted)'); the `counted` column must start with 'counted'; die '-' is the writer's default;
    a row with fewer than six columns (no die) is refused"""
    a = "cd" * 32
    _old_stack_file(tmp_path, (a, "S81", "u1", "M11"))
    for col in ("arm (not counted)", "unrouted", "not the cited database", "", "not counted"):
        (tmp_path / "M10-M11-EXCEPTIONS.tsv").write_text(EXC_H + "u1\tM11\tr\to\t%s\ts81\t-\n" % col)
        assert M.old_stack(tmp_path) == {a}, col
    for col in ("counted", "counted (baseline route)", CNT):
        (tmp_path / "M10-M11-EXCEPTIONS.tsv").write_text(EXC_H + "u1\tM11\tr\to\t%s\t-\t%s\n" % (col, a[:12]))   # die '-' is a wildcard; an M11 record needs the sha
        assert M.old_stack(tmp_path) == set(), col
    capsys.readouterr()
    (tmp_path / "M10-M11-EXCEPTIONS.tsv").write_text(EXC_H + "u1\tM11\n")                                           # two columns: unit + layer only
    assert M.old_stack(tmp_path) == {a} and "1 refused row(s)" in capsys.readouterr().err
    (tmp_path / "M10-M11-EXCEPTIONS.tsv").write_text(EXC_H + "u1\tM11\tr\to\t%s\n" % CNT)                        # five columns: no die
    assert M.old_stack(tmp_path) == {a}


def test_a_non_utf8_file_is_left_untouched_not_a_crash(tmp_path):
    """#251 review: UnicodeDecodeError was not caught in the header branch"""
    p = tmp_path / "evidence" / "COUNTED-BYTES-GONE.tsv"
    p.parent.mkdir()
    raw = b"die\tunit\tsha256\treason\n\xff\xfe\x80 not utf-8\n"
    p.write_bytes(raw)
    assert M.ensure_bytes_gone_file(tmp_path) is False and p.read_bytes() == raw


def test_the_header_upgrade_waits_for_the_flock_and_keeps_a_locked_appenders_row(tmp_path):
    """#251 review: the writer takes the same lock as the row writers (flock on the file itself); a row appended under that lock is never lost"""
    import fcntl
    import threading
    import time
    p = tmp_path / "evidence" / "COUNTED-BYTES-GONE.tsv"
    p.parent.mkdir()
    p.write_text("die\tunit\tsha256\treason\n")
    row = "QC\tx\t%s\treason\t2026-12-18\tm\t0\n" % COLL
    held, released = threading.Event(), threading.Event()

    def appender():
        with open(p, "a") as fh:
            fcntl.flock(fh.fileno(), fcntl.LOCK_EX)
            held.set()
            time.sleep(0.4)
            fh.write(row)
            fh.flush()
            fcntl.flock(fh.fileno(), fcntl.LOCK_UN)
        released.set()

    t = threading.Thread(target=appender)
    t.start()
    assert held.wait(5)
    t0 = time.time()
    got = M.ensure_bytes_gone_file(tmp_path)                    # must block until the appender releases, then see its row
    waited = time.time() - t0
    t.join()
    assert released.is_set() and waited >= 0.3                  # it really waited for the lock
    assert got is False and p.read_text() == "die\tunit\tsha256\treason\n" + row      # the row survived, the old header was not rewritten over it


OLD4 = "die\tunit\tsha256\treason\n"


def _old_file(tmp_path, text=OLD4):
    p = tmp_path / "evidence" / "COUNTED-BYTES-GONE.tsv"
    p.parent.mkdir(exist_ok=True)
    p.write_text(text)
    return p


def _bounded(fn, deadline_s=10.0):
    """run fn in a thread and wait at most deadline_s: a hang regression is a red assertion, not a hung CI job (no pytest-timeout in the repo)"""
    import threading
    out = []
    t = threading.Thread(target=lambda: out.append(fn()), daemon=True)
    t.start()
    t.join(deadline_s)
    assert not t.is_alive(), "call did not return within %.0fs: the lock wait is unbounded" % deadline_s
    return out[0]


def test_the_lock_wait_constant_is_bounded():
    assert 0 < M.HEADER_LOCK_WAIT_S <= 60


def test_a_held_lock_costs_one_skipped_upgrade_not_a_hung_publish(tmp_path, capsys):
    """#253 review: no timeout on the flock let one hung holder hang every publish; a SHARED holder must also block the exclusive writer"""
    import fcntl
    import time
    p = _old_file(tmp_path)
    with open(p) as holder:
        fcntl.flock(holder.fileno(), fcntl.LOCK_SH)
        t0 = time.monotonic()
        assert _bounded(lambda: M.ensure_bytes_gone_file(tmp_path, wait_s=0.3)) is False        # a shared lock excludes an exclusive one: skipped
        assert 0.25 <= time.monotonic() - t0 < 5
    assert p.read_text() == OLD4 and "header upgrade skipped" in capsys.readouterr().err
    assert M.ensure_bytes_gone_file(tmp_path, wait_s=0.3) is True and p.read_text() == HEAD6        # lock free: upgraded


def test_a_file_renamed_over_the_path_is_not_upgraded_through_its_orphan(tmp_path):
    """#253 review: the path was replaced between open and flock: the writer locked the orphaned inode but reported True"""
    import fcntl
    import threading
    import time
    p = _old_file(tmp_path)
    new = tmp_path / "evidence" / "other"
    new.write_text("# replaced by another writer\n")
    with open(p) as holder:
        fcntl.flock(holder.fileno(), fcntl.LOCK_EX)
        out = []
        t = threading.Thread(target=lambda: out.append(M.ensure_bytes_gone_file(tmp_path, wait_s=5)))
        t.start()
        time.sleep(0.3)
        os.replace(new, p)                                    # swapped while the writer waits on the old inode's lock
        fcntl.flock(holder.fileno(), fcntl.LOCK_UN)
    t.join()
    assert out == [False] and p.read_text() == "# replaced by another writer\n"


def test_an_unlocked_append_after_the_read_survives(tmp_path):
    """#253 review (size check dropped): a writer that appends WITHOUT the lock between our read and our write must not lose its row"""
    p = _old_file(tmp_path)
    row = "QC\tx\t%s\tr\t2026-12-18\tm\t0\n" % COLL

    def hook(stage):
        if stage == "after_read":
            with open(p, "a") as fh:
                fh.write(row)
    assert M.ensure_bytes_gone_file(tmp_path, _hook=hook) is False and p.read_text() == OLD4 + row


def test_the_read_happens_after_the_lock(tmp_path):
    """#253 review (read before lock): content replaced under the lock by something of the SAME length must be seen, not the stale header"""
    import fcntl
    import threading
    import time
    p = _old_file(tmp_path)
    same_len = "#" + "x" * (len(OLD4) - 2) + "\n"
    assert len(same_len) == len(OLD4)
    started = threading.Event()
    with open(p, "r+") as holder:
        fcntl.flock(holder.fileno(), fcntl.LOCK_EX)
        out = []
        t = threading.Thread(target=lambda: (started.set(), out.append(M.ensure_bytes_gone_file(tmp_path, wait_s=5))))
        t.start()
        started.wait(5)
        time.sleep(0.3)
        holder.seek(0)
        holder.write(same_len)
        holder.flush()
        fcntl.flock(holder.fileno(), fcntl.LOCK_UN)
    t.join()
    assert out == [False] and p.read_text() == same_len


def test_the_lock_is_held_until_the_header_is_written(tmp_path):
    """#253 review (unlock before write): while the header is being written the lock must still be held"""
    import fcntl
    p = _old_file(tmp_path)
    seen = []

    def hook(stage):
        with open(p) as other:
            try:
                fcntl.flock(other.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
                seen.append((stage, "free"))
                fcntl.flock(other.fileno(), fcntl.LOCK_UN)
            except OSError:
                seen.append((stage, "held"))
    assert M.ensure_bytes_gone_file(tmp_path, _hook=hook) is True
    assert seen == [("after_read", "held"), ("after_write", "held")]


G1 = "1" * 64
G2 = "2" * 64
G3 = "3" * 64
GRT_HEAD = "die\tunit\todb_sha256\tfinding\teffective\tgrt_0021\tkit\tchecked\n"


def _grt_file(tmp_path, *rows):
    ev = tmp_path / "evidence"
    ev.mkdir(exist_ok=True)
    (ev / "GRT-LAYER-FINDINGS.tsv").write_text(GRT_HEAD + "".join("\t".join(r) + "\n" for r in rows))


def test_grt_layer_mismatch_marks_by_sha_only_and_clean_or_unchecked_never_marks(tmp_path):
    """GRT-FLOW-FIX table (#194): only finding == GRT-LAYER-MISMATCH marks; clean = verified clean; no row = not checked; NO-LINE/UNREADABLE advisory"""
    _grt_file(tmp_path, ("KV", "kv3_x", G1, "GRT-LAYER-MISMATCH", "M9", "M7", "/k", "yes"), ("KV", "kv3_y", G2, "clean", "M9", "M9", "/k2", "yes"),
              ("KV", "kv3_z", G3, "GRT-LAYER-NO-LINE", "M9", "", "/k3", "yes"))
    rows = M.apply([row("renamed_unit", die="KV", odb_sha256=G1, signed="yes"), row("y", die="KV", odb_sha256=G2), row("z", die="KV", odb_sha256=G3),
                    row("never_checked", die="KV", odb_sha256="4" * 64)], tmp_path)
    assert rows[0]["grt_layer"] == "GRT layer mismatch: router layer M7 vs effective M9 (kit /k)"          # bound by sha, not by the unit name in the table
    assert [r["grt_layer"] for r in rows[1:]] == ["", "", ""]
    assert ("grt-layer-mismatch", rows[0]["grt_layer"]) in M.mark_classes(rows[0]) and "grt_layer" in M.MARK_COLS
    assert M.class_fix("grt-layer-mismatch")[0] == "re-route" and M.class_fix("grt-layer-mismatch") != M.UNCLASSIFIED
    assert (rows[0]["stage1"], rows[0]["signed"]) == ("yes", "yes")                                          # a mark, no count change


def test_a_later_clean_row_never_clears_a_grt_layer_mismatch(tmp_path):
    _grt_file(tmp_path, ("KV", "kv3_x", G1, "GRT-LAYER-MISMATCH", "M9", "M7", "/k", "yes"), ("KV", "kv3_x", G1, "clean", "M9", "M9", "/k", "yes"))
    assert M.apply([row("x", die="KV", odb_sha256=G1)], tmp_path)[0]["grt_layer"].startswith("GRT layer mismatch")


def test_grt_layer_malformed_rows_are_reported_not_dropped_silently(tmp_path, capsys):
    _grt_file(tmp_path, ("KV", "kv3_x", "not-a-sha", "GRT-LAYER-MISMATCH", "M9", "M7", "/k", "yes"), ("KV", "short"), ("KV", "kv3_y", G2, "BOGUS", "M9", "M9", "/k", "yes"),
              ("KV", "ok", G1, "GRT-LAYER-MISMATCH", "M9", "M7", "/k", "yes"))
    assert list(M.grt_layer_read(tmp_path)) == [G1]
    err = capsys.readouterr().err
    assert "3 malformed row(s) skipped" in err and "GRT-LAYER-FINDINGS.tsv:2" in err


def test_an_old_stack_unit_is_not_marked_twice_by_the_grt_layer_mark(tmp_path):
    """COORD: the 363 counted M8-top-layer databases keep the old-stack mark; the router-layer mark must not double it"""
    lanes_dir(tmp_path, OLD_STACK="%s\tu\tx\tM11\n" % G1)
    _grt_file(tmp_path, ("KV", "kv3_x", G1, "GRT-LAYER-MISMATCH", "M11", "M9", "/k", "yes"))
    r = M.apply([row("x", die="KV", odb_sha256=G1)], tmp_path)[0]
    assert r["old_stack"] == "yes" and r["grt_layer"] == ""


def test_caveat_column_conflict_and_unbound_router_are_not_proven(tmp_path):      # FAM-RECORD-DRC 12-18 (COORD)
    ev = tmp_path / "evidence"; (ev / "SIGNED-DRC-SWEEP2").mkdir(parents=True)
    a, b, c = "a" * 64, "b" * 64, "c" * 64
    (ev / "SIGNED-DRC-SWEEP2" / "results.tsv").write_text(f"u1\t{a}\tOK\t0\t5\t.\t1\t64\tfinal\tcaveat=UNJUDGED_EOL\nu2\t{b}\tOK\t0\t5\nu3\t{c}\tOK\t0\t5\n")
    (ev / "S81-DRC-SWEEP-RESULTS.tsv").write_text(f"u3\t{c}\tOK\t2\t9\n")
    rows = [row("x1", odb_sha256=a, signed="yes"), row("x2", odb_sha256=b, signed="yes", drc_router=""), row("x3", odb_sha256=b, signed="yes", drc_router="", db_verified="PASS")]
    M.set_sweep(tmp_path, rows)
    assert a not in M._SWEEP and M._CAVEAT[a] == 0 and rows[0]["fam_drc"] and M.drc_state(rows[0]) == "unknown"     # labelled caveat column, any file
    assert M.drc_state(rows[1]) == "unknown" and M.drc_state(rows[2]) == "proven"                                    # router not bound -> not proven
    assert list(M._CONFLICTS) == [c] and "SWEEP CONFLICTS (EXTRACTED): 1" in M.sweep_conflict_line()
    M._SWEEP.clear(); M._CAVEAT.clear(); M._CONFLICTS.clear()


def test_conflict_and_caveat_reach_the_published_files(tmp_path):
    from test_stage1_tally import _publish, item
    sha = "6" * 64
    ev = tmp_path / "lanes/evidence"; (ev / "SIGNED-DRC-SWEEP2").mkdir(parents=True)
    (ev / "SIGNED-DRC-SWEEP2" / "results.tsv").write_text(f"a\t{sha}\tOK\t0\n")
    (ev / "S81-DRC-SWEEP-RESULTS.tsv").write_text(f"a\t{sha}\tOK\t3\n")
    rows, lanes = _publish(tmp_path, [item("a", odb_sha256=sha)])
    assert "SWEEP CONFLICTS (EXTRACTED): 1" in (lanes / "PUBLISHED-COUNT.txt").read_text()


def test_router_bound_accepts_numeric_zero_and_not_bool():                          # FAM-RECORD-DRC 12-18 follow-up (1)
    assert M.router_bound(dict(drc_router=0)) and M.router_bound(dict(drc_router=0.0)) and M.router_bound(dict(drc_router="0.0"))
    assert not M.router_bound(dict(drc_router=3)) and not M.router_bound(dict(drc_router=False)) and not M.router_bound(dict(drc_router=""))
    assert M.router_bound(dict(drc_router="", db_verified="PASS"))


def test_same_file_duplicate_sha_with_different_counts_is_a_conflict_and_warns_on_stderr(tmp_path, capsys):      # (2) (3)
    ev = tmp_path / "evidence"; (ev / "SIGNED-DRC-SWEEP2").mkdir(parents=True)
    a, b = "a" * 64, "b" * 64
    (ev / "SIGNED-DRC-SWEEP2" / "results.tsv").write_text(f"u1\t{a}\tOK\t0\nu1\t{a}\tOK\t2\nu2\t{b}\tOK\t1\nu2\t{b}\tOK\t1\n")
    M.set_sweep(tmp_path)
    err = capsys.readouterr().err
    assert list(M._CONFLICTS) == [a] and "TALLY WARNING: 1 database sha(s)" in err and a[:12] in err           # agreeing repeats are not a conflict
    assert "a judged row beats a caveat/FAM row" in err and "later file wins" not in err and "worse count" in err                  # (5) wording
    M._SWEEP.clear(); M._CAVEAT.clear(); M._CONFLICTS.clear()


def test_caveat_token_is_matched_whole_word_inside_any_later_column(tmp_path):                                # (4)
    ev = tmp_path / "evidence"; (ev / "SIGNED-DRC-SWEEP2").mkdir(parents=True)
    a, b, c = "a" * 64, "b" * 64, "c" * 64
    (ev / "SIGNED-DRC-SWEEP2" / "results.tsv").write_text(
        f"u1\t{a}\tOK\t0\t5\tfoo,caveat=UNJUDGED_EOL\nu2\t{b}\tOK\t0\t5\txcaveat=UNJUDGED_EOLy\nu3\t{c}\tOK\t0\t5\tcaveat=UNJUDGED_EOL\n")
    M.set_sweep(tmp_path)
    assert a in M._CAVEAT and a not in M._SWEEP and c in M._CAVEAT and b in M._SWEEP and b not in M._CAVEAT
    M._SWEEP.clear(); M._CAVEAT.clear(); M._CONFLICTS.clear()


def test_conflicting_judged_rows_resolve_to_the_worse_count_and_unknown_caveat_tokens_warn(tmp_path, capsys):
    ev = tmp_path / "evidence"; (ev / "SIGNED-DRC-SWEEP2").mkdir(parents=True)
    a, b = "a" * 64, "b" * 64
    (ev / "SIGNED-DRC-SWEEP2" / "results.tsv").write_text(f"u1\t{a}\tOK\t2\nu1\t{a}\tOK\t0\nu2\t{b}\tOK\t0\t5\tcaveat=UNJUDGED_EOLX\n")
    M.set_sweep(tmp_path)
    err = capsys.readouterr().err
    assert M._SWEEP[a] == 2                                                       # 2 then 0: the worse value, not the last
    assert b in M._SWEEP and b not in M._CAVEAT and "unknown caveat= token" in err and "caveat=UNJUDGED_EOLX" in err
    M._SWEEP.clear(); M._CAVEAT.clear(); M._CONFLICTS.clear()



def test_sweep_rows_ignore_a_row_cut_mid_write(tmp_path):        # #331 review F1
    """a last line without its newline is a row cut mid-write: 'u sha OK 12' must not bind as a judged OK result"""
    ev = tmp_path / "evidence"; (ev / "SIGNED-DRC-SWEEP2").mkdir(parents=True)
    a, b = "a" * 64, "b" * 64
    (ev / "SIGNED-DRC-SWEEP2" / "results.tsv").write_text(f"u1\t{a}\tOK\t0\t5\t.\t1\t64\tfinal\t\th\nu2\t{b}\tOK\t12")
    assert M.set_sweep(tmp_path) == 1 and M._SWEEP == {a: 0}
    M._SWEEP.clear(); M._CAVEAT.clear(); M._CONFLICTS.clear()



# ---- review of #375 (12-19): blank-sha M11 guard, sha prefix, the #core second lookup ------------------------------------------------------------------
def test_a_blank_sha_never_grants_an_m11_record_but_still_grants_m10(tmp_path, capsys):
    a, b = "ef" * 32, "12" * 32
    _old_stack_file(tmp_path, (a, "KV", "u1", "M11"), (b, "KV", "u2", "M10"))
    (tmp_path / "M10-M11-EXCEPTIONS.tsv").write_text(EXC_H + "u1\tM11\tr\to\t%s\tKV\t-\n" % CNT + "u2\tM10\tr\to\t%s\tKV\t-\n" % CNT)
    assert M.old_stack(tmp_path) == {a}                                                  # u2 at M10 keeps its (live-norm) blank-sha grant; u1 at M11 does not
    assert "1 counted M11 row(s) name no db_sha12 and grant nothing at M11 (first 3: u1)" in capsys.readouterr().err
    (tmp_path / "M10-M11-EXCEPTIONS.tsv").write_text(EXC_H + "u1\tM11\tr\to\t%s\tKV\t-\n" % CNT + "u2\tM11\tr\to\t%s\tKV\t-\n" % CNT)
    assert M.old_stack(tmp_path) == {a}                                                  # a blank-sha row at layer M11 still excuses an M10 record
    assert M.granted([("u", "kv", 11, "")], "u", "KV", "1" * 64, 11) is False and M.granted([("u", "kv", 11, "")], "u", "KV", "1" * 64, 10) is True


def test_the_sha_is_matched_by_prefix_not_by_substring():
    sha = "0123456789abcdef" * 4
    assert M.granted([("u", "", 11, sha[:12])], "u", "KV", sha, 11)
    assert not M.granted([("u", "", 11, sha[2:14])], "u", "KV", sha, 11)                 # a substring of the database sha is no grant
    assert not M.granted([("u", "", 11, sha[:12])], "u", "KV", "ff" + sha, 11)


def test_the_derived_mark_is_m12_and_above_only_whatever_the_exception_rows_say(tmp_path):
    """OWNER 12-22: census wire on M10 / M11 (124 nm stack13) is never marked, with or without an exception row of any unit spelling; M12 and above is always marked"""
    sha = "34" * 32
    (tmp_path / "OLD-STACK.tsv").write_text("# h\n")
    for top, want in ((10, ""), (11, ""), (12, "yes"), (13, "yes")):
        for row_unit, granted_unit in (("u#core", "u"), ("u#core", "u#core"), ("u", "u"), ("u", "other")):
            rows = [dict(die="KV", unit=row_unit, stage1="yes", signed="no", basis="EVIDENCE", odb_sha256=sha, wire_top=top, record="r", old_stack="")]
            (tmp_path / "M10-M11-EXCEPTIONS.tsv").write_text(EXC_H + "%s\tM11\tr\to\t%s\tKV\t%s\n" % (granted_unit, CNT, sha[:12]))
            M.apply(rows, tmp_path)
            assert rows[0]["old_stack"] == want, (top, row_unit, granted_unit)


# ---- OWNER 12-23 window-edge dismissal: one DRC-EDGE-WAIVER row per database, never a general switch ------------------------------------------------
import hashlib


def _passes(total):
    """three passes of marker keys: p1 = 0..T-1, p2 = 0..2T-1 (T seen again), p3 = 2T..3T-1 and key 0 (seen in 1, 2 and 3)"""
    return [list(range(total)), list(range(2 * total)), [0] + list(range(2 * total, 3 * total))]


def _key(i):
    return ("Corner Spacing", "M3", 1000 * i, 2000 * i, 1000 * i + 18, 2000 * i + 2)


def _verdict(total=1196, **kw):
    ps = _passes(total)
    first = {}
    for k, p in enumerate(ps, 1):
        for i in p:
            first.setdefault(i, k)
    d = {"grids": [[0, 1, 0, 1]] * 3, "markers": [sum(1 for v in first.values() if v == k) for k in (1, 2, 3)], "reported_per_pass": [len(set(p)) for p in ps], "verdicts": {"first seen in pass %d: ARTEFACT" % k: sum(1 for v in first.values() if v == k) for k in (1, 2, 3)},
         "anomaly": 0, "pass1_real": 0, "pass1_undecided": 0, "pass1_real_or_undecided": []}
    d.update(kw)
    return d


def _write_evidence(folder, total, blocks_extra=None, drop=None, tsv_mut=None, done_mut=None):
    """evidence/EDGE-WAIVER/<sha>/ : p<i>.rpt + p<i>.done.txt for the three passes and verdict.tsv (one row per distinct key); the optional arguments break one thing"""
    folder.mkdir(parents=True, exist_ok=True)
    ps = _passes(total)
    for k, p in enumerate(ps, 1):
        blocks = "".join("violation type: %s\n\tsrcs: net:a%d net:b\n\tbbox = (%.4f, %.4f) - (%.4f, %.4f) on Layer %s\n" % (
            _key(i)[0], i, *(v / 1000 for v in _key(i)[2:]), _key(i)[1]) for i in p)
        if blocks_extra and k == 2:
            blocks += blocks_extra                                        # a second block of an existing key with other srcs: counted once by the keys
        if not (drop and drop == ("rpt", k)):
            (folder / ("p%d.rpt" % k)).write_text(blocks)
        n = blocks.count("violation type:")
        (folder / ("p%d.done.txt" % k)).write_text("rc=0 markers=%d sha=aaaa own=%d\n" % ((done_mut or {}).get(k, n), n))
    rows, first = {}, {}
    for k, p in enumerate(ps, 1):
        for i in p:
            first.setdefault(i, k)
    hdr = "first_pass\tverdict\trule\tlayer\tbox_nm\tnm_to_lines_per_pass\treported_per_pass\tsources\n"
    lines = []
    for i in sorted(first):
        pres = "".join("Y" if i in p else "-" for p in ps)
        lines.append("%d\tARTEFACT\t%s\t%s\t%s\t0;0;0\t%s\tnet:a%d net:b\n" % (first[i], _key(i)[0], _key(i)[1], ",".join(map(str, _key(i)[2:])), pres, i))
    lines = tsv_mut(lines) if tsv_mut else lines
    (folder / "verdict.tsv").write_text(hdr + "".join(lines))


def _edge_fixture(tmp_path, sweep_real=16, total=1196, waiver=None, sweep_rows=None, verdict=None, copy=True, copy_sha=None, evidence=True, **evk):
    sha = "a" * 64
    ev = tmp_path / "evidence" / "SIGNED-DRC-SWEEP2"; ev.mkdir(parents=True)
    (ev / "results.tsv").write_text("\n".join(sweep_rows if sweep_rows is not None else ["u\t%s\tOK\t%d\t%d\t2026-12-14\t1\t64\tfinal\t-" % (sha, sweep_real, total)]) + "\n")
    raw = json.dumps(verdict if verdict is not None else _verdict(total)).encode()
    if copy:
        (tmp_path / "evidence" / "EDGE-WAIVER").mkdir()
        (tmp_path / "evidence" / "EDGE-WAIVER" / (sha + ".json")).write_bytes(raw)
        if evidence:
            _write_evidence(tmp_path / "evidence" / "EDGE-WAIVER" / sha, total, **evk)
    row = dict(die="QC", unit="u", odb_sha256=sha, sweep_real=str(sweep_real), sweep_total=str(total), sweep_row="61cc00834b7b", seam_verdict="work/SEAM-REVIEW/x.json",
               seam_sha256=copy_sha or hashlib.sha256(raw).hexdigest(), artefact=str(total), real="0", undecided="0", anomaly="0", basis=M.EDGE_BASIS)
    row.update(waiver or {})
    (tmp_path / "DRC-EDGE-WAIVER.tsv").write_text("\t".join(M.EDGE_COLUMNS) + "\n" + "\t".join(row[c] for c in M.EDGE_COLUMNS) + "\n")
    r = {"odb_sha256": sha, "stage1": "yes", "signed": "yes", "die": "QC", "unit": "u", "drc_router": 0, "die_obligation": ""}
    return sha, r


def test_edge_waiver_row_dismisses_exactly_its_database(tmp_path):
    sha, r = _edge_fixture(tmp_path)
    M.set_sweep(tmp_path, [r])
    assert M._SWEEP[sha] == 0 and M._EDGE[sha] == 16 and M.drc_state(r) == "proven" and not M._EDGE_BAD
    assert "1 counted unit(s)" in M.edge_waiver_line([r]) and "not re-run" in M.edge_waiver_line([r])
    other = dict(r, odb_sha256="c" * 64)
    assert M.drc_state(other) == "unknown" and M.edge_waiver_line([other]) == ""        # no row for that database: nothing changes


def test_without_a_waiver_row_the_sweep_count_still_fails(tmp_path):
    sha, r = _edge_fixture(tmp_path)
    (tmp_path / "DRC-EDGE-WAIVER.tsv").unlink()
    M.set_sweep(tmp_path, [r])
    assert M._SWEEP[sha] == 16 and M.drc_state(r) == "fail" and not M._EDGE


@pytest.mark.parametrize("change", [
    {"sweep_real": "15"},                 # a count that is not the sweep's current one
    {"sweep_total": "5", "artefact": "5"},   # a total that is not the sweep row's own (the row asserts 5, the sweep says 1196)
    {"artefact": "1195"},                 # not every marker accounted for
    {"real": "1"}, {"undecided": "1"}, {"anomaly": "1"},
    {"basis": "OWNER 12-23: something else"},
    {"seam_sha256": "-"}, {"seam_verdict": ""},
    {"odb_sha256": "a" * 12},
])
def test_edge_waiver_refuses_every_incomplete_row(tmp_path, change):
    sha, r = _edge_fixture(tmp_path, waiver=change)
    M.set_sweep(tmp_path, [r])
    assert M._SWEEP.get(sha) == 16 and M.drc_state(r) == "fail" and M._EDGE_BAD and not M._EDGE
    assert "refused" in M.edge_waiver_line([r])


def test_a_row_total_that_is_not_the_sweep_rows_own_is_refused_even_with_a_matching_verdict(tmp_path):
    sha, r = _edge_fixture(tmp_path, waiver={"sweep_total": "5", "artefact": "5"}, verdict=_verdict(5))          # the row and the verdict agree on 5; the sweep says 1196
    M.set_sweep(tmp_path, [r])
    assert not M._EDGE and "own total" in M._EDGE_BAD[0][1]


def test_a_worse_later_sweep_row_cancels_the_waiver(tmp_path):
    sha = "a" * 64
    rows = ["u\t%s\tOK\t16\t1196\t2026-12-14\t1\t64\tfinal\t-" % sha, "u\t%s\tOK\t17\t1200\t2026-12-20\t1\t64\tfinal\t-" % sha]
    sha, r = _edge_fixture(tmp_path, sweep_rows=rows)
    M.set_sweep(tmp_path, [r])
    assert M._SWEEP[sha] == 17 and M.drc_state(r) == "fail" and M._EDGE_BAD


def test_a_die_obligation_drc_fail_text_stays_a_fail_even_with_a_waiver_row(tmp_path):
    """COORD 12-23: the DRC FAIL text is never lifted by matching: COUNT-AUDIT changes the obligation text per unit in the ledger together with the row"""
    for i, text in enumerate(("DRC FAIL: 16 real markers (fresh drc_truth)", "DRC FAIL: 40 real markers", "DRC FAIL: UNBOUND", "DRC FAIL: merged-DRC pin short; router unbound")):
        d = tmp_path / ("t%d" % i)
        d.mkdir()
        sha, r = _edge_fixture(d)
        r["die_obligation"] = text
        M.set_sweep(d, [r])
        assert M._EDGE[sha] == 16 and M.drc_state(r) == "fail", text


def test_a_caveat_row_is_never_dismissed(tmp_path):
    sha = "a" * 64
    sha, r = _edge_fixture(tmp_path, sweep_rows=["u\t%s\tOK\t16\t1196\t2026-12-14\t1\t64\tfinal\tcaveat=UNJUDGED_EOL" % sha])
    M.set_sweep(tmp_path, [r])
    assert sha not in M._SWEEP and not M._EDGE and M._EDGE_BAD


def test_the_seam_verdict_copy_is_required_and_read(tmp_path):
    for kw, why in (({"copy": False}, "no SEAM verdict copy"),
                    ({"copy_sha": "b" * 64}, "sha256 is not"),
                    ({"verdict": _verdict(anomaly=1)}, "does not show"),
                    ({"verdict": _verdict(pass1_real=1)}, "does not show"),
                    ({"verdict": _verdict(pass1_real_or_undecided=["x"])}, "does not show"),
                    ({"verdict": _verdict(1195)}, "does not show"),                                    # first pass has 1195 markers, the sweep total is 1196
                    ({"verdict": _verdict(verdicts={"first seen in pass 1: ARTEFACT": 1196, "first seen in pass 2: REAL": 2392, "first seen in pass 3: ARTEFACT": 3588})}, "does not show"),
                    ({"verdict": ["not", "a", "dict"]}, "not a readable")):
        d = tmp_path / ("c%d" % abs(hash(str(kw))))
        d.mkdir()
        sha, r = _edge_fixture(d, **kw)
        M.set_sweep(d, [r])
        assert M._SWEEP.get(sha) == 16 and M.drc_state(r) == "fail" and not M._EDGE and why in M._EDGE_BAD[0][1], (kw, M._EDGE_BAD)


def test_the_report_line_is_in_the_stage1_summary_and_the_published_count():
    import inspect
    import stage1_tally as S1
    src = inspect.getsource(S1._write_locked)
    for target in ("STAGE1-SUMMARY.txt", "PUBLISHED-COUNT.txt"):
        seg = src[src.index(target):]
        seg = seg[:seg.index("_put(", 10)] if "_put(" in seg[10:] else seg
        assert "tally_marks.edge_waiver_line(rows)" in seg, target


# ---- COORD 12-23: the export gate reuses this table (edge_dismissed), never a second check ----------------------------------------------------------
def _gate_mark(tmp_path, real, **kw):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "die_plan"))
    import export_gate as EG
    sha, _ = _edge_fixture(tmp_path, **kw)
    truth = dict(odb_sha256=sha, real_candidates=real)
    return EG.gate(dict(drc_truth=[truth]), sha, "qwen_compute", None, waived=M.edge_dismissed(tmp_path))


def test_export_gate_passes_real_candidates_only_when_the_waiver_row_covers_them(tmp_path):
    assert _gate_mark(tmp_path, 16) is None                                       # the row dismisses 16 markers of exactly this database
    (tmp_path / "x").mkdir()
    assert _gate_mark(tmp_path / "x", 17) == "DRC-FAIL real 17"                    # one more than the row covers: stays FAIL
    (tmp_path / "w").mkdir()
    assert _gate_mark(tmp_path / "w", 15) == "DRC-FAIL real 15"                    # the row dismisses MORE than this record has: not the same state, stays FAIL (== not >=)


def test_export_gate_stays_fail_without_a_valid_row(tmp_path):
    assert _gate_mark(tmp_path, 16, waiver={"basis": "something else"}) == "DRC-FAIL real 16"
    (tmp_path / "y").mkdir()
    assert _gate_mark(tmp_path / "y", 16, copy=False) == "DRC-FAIL real 16"        # the SEAM verdict copy is missing: the same refusal as the tally's
    (tmp_path / "z").mkdir()
    sha, _ = _edge_fixture(tmp_path / "z")
    import export_gate as EG
    assert EG.gate(dict(drc_truth=[dict(odb_sha256=sha, real_candidates=16)]), sha, "qwen_compute", None) == "DRC-FAIL real 16"     # no table handed in
    assert EG.gate(dict(drc_truth=[dict(odb_sha256=sha, real_candidates=16)]), sha, "qwen_compute", None, waived={"b" * 64: 99}) == "DRC-FAIL real 16"   # another database's row


# ---- COORD 12-23: the verdict rows are SET-EQUAL to the distinct markers of the per-pass reports (hd_spn: 3395 per-pass sum, 3394 distinct) ----------
def _edge_refusal(tmp_path, name, **kw):
    d = tmp_path / name
    d.mkdir()
    sha, r = _edge_fixture(d, **kw)
    M.set_sweep(d, [r])
    return M._EDGE_BAD[0][1] if M._EDGE_BAD else None, M._EDGE.get(sha)


def test_a_marker_seen_in_several_passes_is_counted_once_and_passes(tmp_path):
    why, dismissed = _edge_refusal(tmp_path, "ok")
    assert why is None and dismissed == 16                      # key 0 is in all three passes, T keys of pass 2 are pass 1's again: per-pass sum > distinct rows


def test_a_block_repeated_word_for_word_is_one_marker_and_one_with_other_srcs_is_refused(tmp_path):
    """PR #1223 review: equal rule, layer and box with another net is a second violation; it must not hide behind the first"""
    same = "violation type: Corner Spacing\n\tsrcs:  net:a0 net:b \n\tbbox = (0.0000, 0.0000) - (0.0180, 0.0020) on Layer M3\n"       # key 0 again, other whitespace
    assert _edge_refusal(tmp_path, "dup", blocks_extra=same) == (None, 16)
    why, dismissed = _edge_refusal(tmp_path, "other", blocks_extra=same.replace("net:a0", "net:other"))
    assert "pass 2: marker" in why and "different texts" in why and dismissed is None


def test_one_distinct_marker_missing_from_the_verdict_fails(tmp_path):
    why, _ = _edge_refusal(tmp_path, "m", tsv_mut=lambda lines: lines[:-1])
    assert "1 missing, 0 extra" in why


def test_an_invented_verdict_row_fails(tmp_path):
    inv = "1\tARTEFACT\tCorner Spacing\tM3\t9,9,9,9\t0;0;0\tY--\tnet:x\n"
    why, _ = _edge_refusal(tmp_path, "i", tsv_mut=lambda lines: lines + [inv])
    assert "0 missing, 1 extra" in why


def test_a_missing_pass_report_or_done_file_fails(tmp_path):
    assert "pass 2 report" in _edge_refusal(tmp_path, "r", drop=("rpt", 2))[0]
    assert "no per-pass marker evidence" in _edge_refusal(tmp_path, "n", evidence=False)[0]


def test_a_pass_total_that_is_not_its_rows_fails(tmp_path):
    assert "done.txt markers=5 is not the report's" in _edge_refusal(tmp_path, "t", done_mut={1: 5})[0]


def test_a_marker_with_two_verdicts_or_twice_in_the_rows_stops(tmp_path):
    why, _ = _edge_refusal(tmp_path, "v", tsv_mut=lambda lines: lines + [lines[0].replace("ARTEFACT", "REAL")])
    assert "twice with different verdicts" in why
    why, _ = _edge_refusal(tmp_path, "w", tsv_mut=lambda lines: lines + [lines[0]])
    assert "twice" in why and "different" not in why


def test_a_non_artefact_row_or_wrong_first_pass_or_presence_fails(tmp_path):
    assert "not ARTEFACT" in _edge_refusal(tmp_path, "a", tsv_mut=lambda lines: [lines[0].replace("ARTEFACT", "UNDECIDED")] + lines[1:])[0]
    assert "first pass" in _edge_refusal(tmp_path, "b", tsv_mut=lambda lines: [lines[0].replace("1\tARTEFACT", "2\tARTEFACT", 1)] + lines[1:])[0]
    assert "presence" in _edge_refusal(tmp_path, "c", tsv_mut=lambda lines: [lines[0].replace("YYY", "Y--")] + lines[1:])[0]


def test_the_verdict_json_counts_must_be_the_rows_counts(tmp_path):
    v = _verdict()
    v["verdicts"] = dict(v["verdicts"], **{"first seen in pass 3: ARTEFACT": v["verdicts"]["first seen in pass 3: ARTEFACT"] + 1})
    assert "first-seen counts" in _edge_refusal(tmp_path, "j", verdict=v)[0]
    v = _verdict()
    v["reported_per_pass"][1] += 1
    assert "distinct markers" in _edge_refusal(tmp_path, "k", verdict=v)[0]


def test_a_report_block_without_a_bbox_fails(tmp_path):
    why, _ = _edge_refusal(tmp_path, "x", blocks_extra="violation type: Corner Spacing\n\tsrcs: net:q\n")
    assert "without a bbox" in why


def test_a_report_with_more_distinct_markers_than_the_verdict_json_says_fails(tmp_path):
    v = _verdict()
    v["reported_per_pass"][1] -= 1                                    # the other direction: no tolerance either way
    assert "distinct markers" in _edge_refusal(tmp_path, "more", verdict=v)[0]


def test_an_empty_verdict_tsv_refuses_and_does_not_raise(tmp_path):
    d = tmp_path / "e"; d.mkdir()
    sha, r = _edge_fixture(d)
    (d / "evidence" / "EDGE-WAIVER" / sha / "verdict.tsv").write_text("")
    M.set_sweep(d, [r])
    assert "empty" in M._EDGE_BAD[0][1] and sha not in M._EDGE


@pytest.mark.parametrize("name", ["p2.rpt", "p1.done.txt", "verdict.tsv"])
def test_a_non_utf8_evidence_file_refuses_and_does_not_raise(tmp_path, name):
    d = tmp_path / "u"; d.mkdir()
    sha, r = _edge_fixture(d)
    (d / "evidence" / "EDGE-WAIVER" / sha / name).write_bytes(b"\xff\xfe\x80 not utf-8\n")
    M.set_sweep(d, [r])
    assert M._EDGE_BAD and sha not in M._EDGE


def test_a_marker_seen_in_two_passes_is_filed_under_its_first_pass_and_still_passes(tmp_path):
    """COORD 12-24 (hd_spn be95616542fa): markers[] counts rows by FIRST pass, reported_per_pass is what each report holds; key 0 is in passes 1, 2 and 3"""
    v = _verdict()
    assert v["markers"][1] != v["reported_per_pass"][1] and v["reported_per_pass"][2] == v["markers"][2] + 1 and not _edge_refusal(tmp_path, "rep", verdict=v)[0]


def test_a_verdict_without_reported_per_pass_is_computed_from_the_reports_and_rows(tmp_path):
    v = _verdict()
    del v["reported_per_pass"]
    assert not _edge_refusal(tmp_path, "norpp", verdict=v)[0]
    why = _edge_refusal(tmp_path, "norpp2", verdict=dict(v), tsv_mut=lambda ls: [l.replace("YYY", "YY-", 1) for l in ls])[0]
    assert why and "presence strings" in why


def test_reported_per_pass_must_be_one_int_per_pass(tmp_path):
    for bad in ([1, 2], "x", [1196, 2392, "3"], [1196, 2392, True]):
        v = _verdict()
        v["reported_per_pass"] = bad
        assert "reported_per_pass" in _edge_refusal(tmp_path, "bad%d" % len(str(bad)), verdict=v)[0], bad


def test_a_marker_of_a_pass_report_with_no_verdict_row_is_refused(tmp_path):
    why, _ = _edge_refusal(tmp_path, "miss", tsv_mut=lambda ls: ls[:-1])
    assert "missing" in why and "1 missing" in why


# ---- OWNER 12-23 question 2: strap-margin-only errors (second exact basis, evidence lanes/evidence/STRAP-MARGIN/<sha>/margin.tsv) ------------------------
def _margin_rows(idx, over=None):
    over = over or {}
    rows = []
    for i in idx:
        k = _key(i)
        r = dict(rule=k[0], layer=k[1], box_nm="%d,%d,%d,%d" % k[2:], net="clknet_x%d" % i, required_layer_nm="72", required_net_nm="64", required_nm="72", dist_a_nm="80",
                 method_a="meas.py (odb shapes)", dist_b_nm="80", method_b="seam drc_passes", nearest_layer="M6", nearest_net="VDD", nearest_box_nm="6516,1453728,615756,1454016")
        r.update(over.get(i, {}))
        rows.append(r)
    return rows


def _strap_fixture(tmp_path, real=(0, 1), undec=(2,), rows=None, sha_line=True, header=None, write=True, waiver=None, tsv_label=None, vmod=None, **kw):
    """a unit whose 1196 markers are ARTEFACT (window edge) except `real` (REAL) and `undec` (UNDECIDED), the strap-margin basis, and the margin table for them"""
    total, sha = 1196, "a" * 64
    labels = {i: "REAL" for i in real}
    labels.update({i: "UNDECIDED" for i in undec})
    v = _verdict(total)
    first = {}
    for k, p in enumerate(_passes(total), 1):
        for i in p:
            first.setdefault(i, k)
    cnt = {}
    for i, k in first.items():
        key = "first seen in pass %d: %s" % (k, labels.get(i, "ARTEFACT"))
        cnt[key] = cnt.get(key, 0) + 1
    v.update(verdicts=cnt, pass1_real=len(real), pass1_undecided=len(undec), pass1_real_or_undecided=["x"] * (len(real) + len(undec)))
    if vmod:
        vmod(v)

    def mut(lines):
        out = list(lines)
        for i, lab in labels.items():
            out[i] = out[i].replace("\tARTEFACT\t", "\t%s\t" % (tsv_label or lab), 1)
        return out
    n = len(labels)
    w = dict(basis=M.STRAP_BASIS, real=str(n), artefact=str(total - n))
    w.update(waiver or {})
    sha, r = _edge_fixture(tmp_path, verdict=v, waiver=w, tsv_mut=mut, **kw)
    if write:
        d = tmp_path / "evidence" / M.STRAP_DIR / sha
        d.mkdir(parents=True)
        hdr = list(header or M.STRAP_COLUMNS)
        rr = _margin_rows(list(real) + list(undec)) if rows is None else rows
        lines = ["# odb_sha256 %s" % (sha if sha_line is True else sha_line), "\t".join(hdr)] + ["\t".join(x.get(c, "") for c in M.STRAP_COLUMNS) if isinstance(x, dict) else x for x in rr]
        (d / "margin.tsv").write_text("\n".join(lines) + "\n")
    return sha, r


def _strap_refusal(tmp_path, name, **kw):
    d = tmp_path / name
    d.mkdir()
    sha, r = _strap_fixture(d, **kw)
    M.set_sweep(d, [r])
    return (M._EDGE_BAD[0][1] if M._EDGE_BAD else None), M._EDGE.get(sha), M.drc_state(r)


def test_strap_margin_row_with_a_complete_table_dismisses_its_markers_in_a_mixed_unit(tmp_path):
    why, dismissed, state = _strap_refusal(tmp_path, "ok")
    assert why is None and dismissed == 16 and state == "proven"        # 1193 window-edge ARTEFACT markers + 2 REAL + 1 UNDECIDED, each under exactly one class


@pytest.mark.parametrize("name,kw,expect", [
    ("below_a", dict(rows=_margin_rows([0, 1, 2], over={1: {"dist_a_nm": "71", "dist_b_nm": "71"}})), "below the required"),
    ("below_b_only", dict(rows=_margin_rows([0, 1, 2], over={1: {"dist_a_nm": "80", "dist_b_nm": "72"}})), "differ"),                 # one measurement short, the other fine
    ("below_both_agree", dict(rows=_margin_rows([0, 1, 2], over={2: {"dist_a_nm": "70", "dist_b_nm": "70"}})), "below the required"),
    ("one_short_by_1nm", dict(rows=_margin_rows([0, 1, 2], over={1: {"dist_a_nm": "71", "dist_b_nm": "72"}})), "below the required"),
    ("unmeasured", dict(rows=_margin_rows([0, 1, 2], over={0: {"dist_a_nm": ""}})), "unmeasured"),
    ("not_numeric", dict(rows=_margin_rows([0, 1, 2], over={0: {"dist_b_nm": "n/a"}})), "unmeasured"),
    ("disagree", dict(rows=_margin_rows([0, 1, 2], over={1: {"dist_b_nm": "83"}})), "differ"),
    ("same_method", dict(rows=_margin_rows([0, 1, 2], over={1: {"method_b": "meas.py (odb shapes)"}})), "two different methods"),
    ("required_not_max", dict(rows=_margin_rows([0, 1, 2], over={1: {"required_nm": "64"}})), "is not max"),
    ("required_all_zero", dict(rows=_margin_rows([0, 1, 2], over={1: {"required_layer_nm": "0", "required_net_nm": "0", "required_nm": "0", "dist_a_nm": "0", "dist_b_nm": "0"}})), "is not max"),
    ("required_net_wins", dict(rows=_margin_rows([0, 1, 2], over={1: {"required_net_nm": "90", "required_nm": "90"}})), "below the required"),
    ("no_nearest", dict(rows=_margin_rows([0, 1, 2], over={1: {"nearest_layer": ""}})), "no nearest real metal"),
    ("marker_missing", dict(rows=_margin_rows([0, 1])), "1 missing"),
    ("extra_marker", dict(rows=_margin_rows([0, 1, 2, 5])), "1 extra"),
    ("duplicate", dict(rows=_margin_rows([0, 1, 2, 2])), "twice"),
    ("other_sha", dict(sha_line="b" * 64), "does not name this database sha"),
    ("no_table", dict(write=False), "no strap-margin table"),
    ("bad_header", dict(header=["rule", "layer"]), "header is not"),
    ("short_row", dict(rows=_margin_rows([0, 1, 2]) + ["rule\tlayer"]), "fields"),
    ("artefact_called_real_without_row", dict(real=(0, 1, 7), rows=_margin_rows([0, 1, 2])), "1 missing"),
])
def test_strap_margin_refuses_each_condition_alone(tmp_path, name, kw, expect):
    why, dismissed, state = _strap_refusal(tmp_path, name, **kw)
    assert why is not None and expect in why and dismissed is None and state == "fail", (name, why)


def test_real_markers_are_only_accepted_under_the_strap_margin_basis_and_the_row_counts_must_add_up(tmp_path):
    assert "does not show every marker" in (_strap_refusal(tmp_path, "edge", waiver=dict(basis=M.EDGE_BASIS, real="0", artefact="1196"))[0] or "")
    assert "must be >= 1" in _strap_refusal(tmp_path, "r0b", waiver=dict(real="0", artefact="1196"))[0]
    assert "artefact + real 1193 is not the 1196 distinct" in _strap_refusal(tmp_path, "sum", waiver=dict(artefact="1190"))[0]
    assert "undecided/anomaly not 0" in _strap_refusal(tmp_path, "und", waiver=dict(undecided="1"))[0]
    assert "waiver row says real" in _strap_refusal(tmp_path, "cnt", waiver=dict(real="4", artefact="1192"))[0]


def test_a_real_row_in_verdict_tsv_under_the_edge_basis_is_refused_even_when_the_json_says_artefact(tmp_path):
    d = tmp_path / "e2"
    d.mkdir()
    sha, r = _edge_fixture(d, tsv_mut=lambda lines: [lines[0].replace("\tARTEFACT\t", "\tREAL\t", 1)] + lines[1:])
    M.set_sweep(d, [r])
    assert "REAL / UNDECIDED only under the strap-margin basis" in M._EDGE_BAD[0][1] and sha not in M._EDGE


@pytest.mark.parametrize("name,vmod", [
    ("label", lambda v: v["verdicts"].update({"first seen in pass 3: OTHER": 1})),
    ("anomaly", lambda v: v.update(anomaly=1)),
    ("pass1_real_too_many", lambda v: v.update(pass1_real=5)),
])
def test_a_strap_margin_verdict_json_must_still_show_no_anomaly_and_only_known_labels(tmp_path, name, vmod):
    assert _strap_refusal(tmp_path, name, vmod=vmod)[0] is not None


def test_an_edge_basis_row_is_unchanged_by_the_new_class(tmp_path):
    why, dismissed = _edge_refusal(tmp_path, "edge_ok")
    assert why is None and dismissed == 16
    assert M.EDGE_BASIS != M.STRAP_BASIS and M.STRAP_BASIS == "OWNER 12-23: strap-margin-only errors dismissed"


def test_a_strap_margin_row_goes_through_the_real_publish_path(tmp_path):
    """test-new-classes-live (#29): publish a unit of the new class through stage1_tally.write; it is DRC proven and the report line counts it"""
    from test_stage1_tally import _publish, item
    sha, _ = _strap_fixture(tmp_path / "lanes")
    src = "x:/ECTLK/q3__302.4x172.8/signoff.json"
    rows, lanes = _publish(tmp_path, [item("mod_d", src=src, odb_sha256=sha, drc_router=0)])
    d = [r for r in rows if r.get("odb_sha256") == sha][0]
    assert d["stage1"] == "yes" and M._EDGE.get(sha) == 16 and M.drc_state(d) == "proven"
    txt = (lanes / "PUBLISHED-COUNT.txt").read_text()
    assert "1 counted unit(s) have their sweep markers dismissed" in txt and "1 of them with strap-margin markers dismissed" in txt


def test_a_strap_margin_row_with_a_marker_repeated_in_two_passes_passes_and_a_wrong_reported_count_refuses(tmp_path):
    """#1083's reported_per_pass rule holds under the strap-margin basis too (hd_spn: markers[] counts first-seen, reported_per_pass what each report holds)"""
    v = _verdict()
    assert v["markers"][1] != v["reported_per_pass"][1] and v["reported_per_pass"][2] == v["markers"][2] + 1
    why, dismissed, state = _strap_refusal(tmp_path, "rep_ok")
    assert why is None and dismissed == 16 and state == "proven"

    def wrong(v):
        v["reported_per_pass"] = [v["reported_per_pass"][0], v["reported_per_pass"][1], v["reported_per_pass"][2] - 1]
    why, dismissed, _ = _strap_refusal(tmp_path, "rep_bad", vmod=wrong)
    assert why and "reported_per_pass says" in why and dismissed is None


# ---- WAIVER-DUP 12-25 (COUNT; slw_fe_v2__cle312294d: 1125 blocks, 1087 distinct, 38 markers printed twice, only a drc_truth row) ---------------------
def _dup_case(tmp_path, monkeypatch, name, dup=2, raw=None, real=16, waiver=None, sweep=None, other=None, **kw):
    """the strap fixture with the first `dup` blocks of the pass 1 report printed twice; the only count of the database is a drc_truth row (markers = raw blocks)"""
    d = tmp_path / name
    d.mkdir()
    total = 1196 + dup
    sha, r = _strap_fixture(d, sweep_rows=sweep or ["# no sweep row"], waiver=dict(dict(sweep_total=str(total)), **(waiver or {})), **kw)
    e = d / "evidence" / "EDGE-WAIVER" / sha
    blocks = (e / "p1.rpt").read_text().split("violation type:")
    (e / "p1.rpt").write_text("violation type:".join(blocks + [b.replace(*other) if other else b for b in blocks[1:1 + dup]]))
    (e / "p1.done.txt").write_text("rc=0 markers=%d\n" % total)
    monkeypatch.setattr(M, "drc_truth_check", lambda lanes, rows: [dict(sha=sha, unit="u", real=real, real_before=real, unjudged=0, markers=total if raw is None else raw)])
    M.set_sweep(d, [r])
    return (M._EDGE_BAD[0][1] if M._EDGE_BAD else None), M._EDGE.get(sha), M.drc_state(r)


def test_markers_printed_twice_with_only_a_drc_truth_row_pass(tmp_path, monkeypatch):
    assert _dup_case(tmp_path, monkeypatch, "ok") == (None, 16, "proven")
    assert _dup_case(tmp_path, monkeypatch, "nodup", dup=0) == (None, 16, "proven")


@pytest.mark.parametrize("name,kw,expect", [
    ("raw_plus_one", dict(waiver={"sweep_total": "1199"}), "own total"),
    ("raw_minus_one", dict(waiver={"sweep_total": "1197"}), "own total"),
    ("distinct_as_total", dict(waiver={"sweep_total": "1196"}), "own total"),
    ("row_and_waiver_agree_on_a_wrong_raw_count", dict(raw=1199, waiver={"sweep_total": "1199"}), "is not the 1198 violation blocks"),
    ("row_and_waiver_agree_on_the_distinct_count", dict(raw=1196, waiver={"sweep_total": "1196"}), "is not the 1198 violation blocks"),
    ("artefact_counts_the_raw_blocks", dict(waiver={"artefact": "1195"}), "is not the 1196 distinct"),
    ("artefact_one_short", dict(waiver={"artefact": "1192"}), "is not the 1196 distinct"),
    ("verdict_counts_raw_blocks", dict(vmod=lambda v: v["markers"].__setitem__(0, 1198)), "1198 of 1196 distinct"),
    ("same_box_other_net", dict(other=("net:a1 ", "net:clk ")), "different texts"),
    ("sweep_real", dict(waiver={"sweep_real": "15"}), "not the current sweep count"),
    ("margin_row_removed", dict(rows=_margin_rows([0, 1])), "1 missing"),
    ("margin_71", dict(rows=_margin_rows([0, 1, 2], over={1: {"dist_a_nm": "71", "dist_b_nm": "71"}})), "below the required"),
])
def test_markers_printed_twice_refuse_each_wrong_number(tmp_path, monkeypatch, name, kw, expect):
    why, dismissed, state = _dup_case(tmp_path, monkeypatch, name, **kw)
    assert why is not None and expect in why and dismissed is None and state == "fail", (name, why)


def test_a_sweep_rows_total_stays_valid_next_to_a_drc_truth_row(tmp_path, monkeypatch):
    sweep = ["u\t%s\tOK\t16\t1198\t2026-12-14\t1\t64\tfinal\t-" % ("a" * 64)]
    assert _dup_case(tmp_path, monkeypatch, "both", raw=1300, sweep=sweep) == (None, 16, "proven")      # the report has the sweep row's 1198 blocks


def test_a_drc_truth_total_does_not_outlive_its_read(tmp_path, monkeypatch):
    assert _dup_case(tmp_path, monkeypatch, "first")[1] == 16
    monkeypatch.undo()
    M._SWEEP.clear()
    M._apply_drc_truth(tmp_path / "first")
    assert not M._TRUTH_TOTAL


def test_the_markers_column_of_a_real_drc_truth_row_reaches_the_waiver_check(tmp_path):
    """no mock: DRC-TRUTH-RESULTS.tsv + result.json are read by drc_truth_rows"""
    from test_drc_truth_results import put, result, tsv
    sha, r = _strap_fixture(tmp_path, sweep_rows=["# no sweep row"])
    tsv(tmp_path, put(tmp_path, "u", result(sha, real=16, before=16, markers=1196)))
    M.set_sweep(tmp_path, [r])
    assert not M._EDGE_BAD and M._EDGE[sha] == 16 and M.drc_state(r) == "proven" and M._TRUTH_TOTAL == {(sha, 16): 1196}
    tsv(tmp_path, put(tmp_path, "u", result(sha, real=16, before=16, markers=1197)))
    M.set_sweep(tmp_path, [r])
    assert "own total" in M._EDGE_BAD[0][1] and not M._EDGE
