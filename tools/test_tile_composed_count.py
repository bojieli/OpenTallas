"""OWNER 12-06: a tile-composed column counts as signed off, reported SEPARATELY ("signed off (tile-composed)") inside the headline total.
Derivation rule (METHODOLOGY.md, 'Tile-composed types'): type in signed_types AND in plan entry abutment_credited.  built-signed = total - tile-composed."""
import json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import count_hourly as C  # noqa: E402
import release_tree_plan as R  # noqa: E402

LEF, LEF_BAD, CON = "ab" * 32, "cd" * 32, "ef" * 32
REC1, REC2 = "11" * 32, "22" * 32


def cache(credited=("col_a",), signed=("col_a", "flat_b")):
    plan = dict(die="s81", signed_types={t: ["r"] for t in signed}, signed_designs={}, plan_types={t: t for t in signed},
                abutment_credited={t: ["ot_s81_bftile"] for t in credited}, abutment_tiles=["ot_s81_bftile"])
    return dict(plans=dict(p=plan), generated="2026-12-06T10:00:00")


def test_row_total_includes_composed_and_labels_it_apart():
    row = C.rate_row(cache(), "2026-12-06 10:05")
    assert row.split()[2] == "2" and "s81=0+2t" in row and "composed=s81:1" in row      # total 2 = 1 built-signed + 1 tile-composed
    assert C.composed_by_die(cache()) == {"s81": 1}
    h = C.headline(row)
    assert "current plan 2 (built-signed 1 + signed off (tile-composed) 1 (s81 1))" in h and "signed any plan 2" in h


def test_no_composed_field_when_none_and_headline_unchanged():
    row = C.rate_row(cache(credited=()), "2026-12-06 10:05")
    assert "composed" not in row and "current plan 2 |" in C.headline(row)


def test_credit_without_signed_type_is_not_counted_as_composed():
    assert C.composed_by_die(cache(credited=("col_a",), signed=("flat_b",))) == {}


def test_census_labels_composed_types_and_does_not_add_them_twice():
    cen = C.explorer_census(cache(), [])
    cur = {x["name"]: x for x in cen["dies"]["s81"]["current"]}
    assert cur["col_a"]["composition"] == "signed off (tile-composed)" and "composition" not in cur["flat_b"]
    assert cen["summary"]["current"] == 2 and cen["summary"]["tile_composed"] == 1 and cen["summary"]["any"] == 2


def comp(*tiles):
    ent = dict(form="abutted", glue="none", tiles=list(tiles))
    return R.composition_doc("s81", read=lambda p: json.dumps(dict(schema="diecomp.composition.v1", types=dict(t=ent))))


def rec(sha, name):
    return dict(scan_host="e", path="/k/%s/signoff/signoff.json" % name, name=name, top=None, generated="2026-12-06T01:00:00", mgd_need=sha)


def row(mod, sha, lef=LEF, odb="o", exp="/x"):
    return dict(die="s81", module=mod, rec=sha, contract=CON, lef_sha256=lef, odb_sha256=odb, export=exp)


def credit(recs, rows, *tiles):
    return R.abutment_credit("s81", {}, dict(t="t_m"), comp(*tiles), recs, {}, contract_rows=rows)[:2]


def test_negative_controls_unsigned_tile_lef_mismatch_unexported_do_not_count():
    a = dict(module="tile_a", count=1, contract=CON, lef_sha256=LEF)
    b = dict(module="tile_b", count=1, contract=CON, lef_sha256=LEF)
    good = [rec(REC1, "tile_a"), rec(REC2, "tile_b")]
    rows = [row("tile_a", REC1), row("tile_b", REC2)]
    assert credit(good, rows, a, b)[0] == {"t": ["tile_a", "tile_b"]}                    # control: all signed, matching, exported
    assert not credit(good[:1], rows[:1], a, b)[0]                                         # one tile unsigned
    assert not credit(good, [rows[0], row("tile_b", REC2, lef=LEF_BAD)], a, b)[0]         # LEF mismatch
    assert not credit(good, [rows[0], row("tile_b", REC2, odb="", exp="")], a, b)[0]      # no exported record
    assert not credit(good, rows, dict(a, lef_sha256=None), b)[0]                          # composition names no LEF


def test_tile_waiting_only_for_merged_drc_still_credits_stage_one():
    """OWNER 12-06: merged DRC is stage 3.  split_mgd drops the record from the signed-off set, the tile credit keeps it (a FAIL stays out)."""
    r = rec(REC1, "tile_a")
    r["mgd_need"] = REC1
    kept, gone = R.split_mgd([r], set(), set())
    assert not kept and gone[0]["retired"].startswith("MERGED-DRC-PENDING")
    tile_recs = kept + [{k: v for k, v in g.items() if k != "retired"} for g in gone if str(g.get("retired", "")).startswith("MERGED-DRC-PENDING")]
    a = dict(module="tile_a", count=1, contract=CON, lef_sha256=LEF)
    assert credit(tile_recs, [row("tile_a", REC1)], a)[0] == {"t": ["tile_a"]}
    r["odb_sha"] = "ff" * 32
    kept, gone = R.split_mgd([r], set(), {"ff" * 32})                     # real merged-DRC FAIL of this database
    assert not [g for g in gone if str(g["retired"]).startswith("MERGED-DRC-PENDING")]


def test_merged_drc_fail_of_a_tile_does_not_gate_stage_one_but_a_route_short_does():
    """OWNER 12-06: merged DRC (stage 3), FAIL included, never gates stage-1 tile credit; a real route short still keeps the tile out"""
    r = rec(REC1, "tile_a")
    r["mgd_need"] = REC1
    r["odb_sha"] = "ee" * 32
    kept, gone = R.split_mgd([r], set(), {"ee" * 32})
    assert not kept and gone[0]["retired"].startswith("KNOWN-DEFECT[C-MERGED-DRC]")
    _mgd = lambda g: str(g.get("retired", "")).startswith(("MERGED-DRC-PENDING", "KNOWN-DEFECT[C-MERGED-DRC]")) or g.get("known_defect") == "C-MERGED-DRC"
    assert [g for g in gone if _mgd(g)]
    assert not _mgd(dict(retired="DO_NOT_COUNT x", known_defect="C-ROUTE-DRC-REAL"))
    assert _mgd(dict(retired="DO_NOT_COUNT x", known_defect="C-MERGED-DRC"))
