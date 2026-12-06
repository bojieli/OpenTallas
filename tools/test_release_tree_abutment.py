"""OWNER 12-03: a type DIECOMP composes of abutted tiles counts when every tile is signed off; obligations never gate."""
import json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import release_tree_plan as R  # noqa: E402
import archive_gate as G  # noqa: E402
import count_hourly as C  # noqa: E402


def rec(name, **kw):
    return dict(dict(scan_host="epyc2", path="/k/%s/signoff/signoff.json" % name, name=name, top=None, generated="2026-12-03T10:00:00"), **kw)


def doc(**entry):
    e = dict(form="abutted", glue="none", tiles=[dict(module="kv_col", count=4), dict(module="kv_strip_e", count=1)],
             obligations=[dict(kind="seam_drc", status="open"), dict(kind="seam_timing", status="fail")])
    e.update(entry)
    return R.composition_doc("qwen_kvsys", read=lambda p: json.dumps(dict(schema="diecomp.composition.v1", types=dict(kv_hgi=e))))


def credit(recs, d=None, st=None, names=None):
    st = {} if st is None else st
    return st, R.abutment_credit("qwen_kvsys", st, dict(kv_hgi="kv_hgi_m"), d or doc(), recs, names or {})


def test_counts_only_when_every_tile_is_signed_and_obligations_do_not_gate():
    st, (cred, waiting, tiles, obl) = credit([rec("kv_col")])
    assert st == {} and not cred and "kv_strip_e" in waiting["kv_hgi"][0] and tiles == {"kv_col", "kv_strip_e"}
    st, (cred, waiting, _, obl) = credit([rec("kv_col"), rec("dp_kv_strip_e", top="kv_strip_e")])
    assert cred == {"kv_hgi": ["kv_col", "kv_strip_e"]} and not waiting
    assert len(st["kv_hgi"]) == 2 and st["kv_hgi"][0].startswith("epyc2:/k/kv_col/") and "ABUTMENT kv_colx4,kv_strip_ex1" in st["kv_hgi"][0]
    assert obl["kv_hgi"] == ["seam_drc open", "seam_timing fail"]


def test_unusable_entries_flat_types_and_unproven_contracts_do_not_count():
    both = [rec("kv_col"), rec("kv_strip_e")]
    assert credit(both, doc(glue="parent routes"))[0] == {}
    assert credit(both, doc(tiles=[]))[0] == {}
    assert credit(both, doc(form="flat"))[0] == {}
    pinned = doc(tiles=[dict(module="kv_col", count=4, contract="abc")])
    assert credit(both, pinned)[0] == {}
    assert credit([rec("kv_col", contract="abc")], pinned)[0]
    assert R.composition_doc("x", read=lambda p: None) == {}


def test_archive_needs_every_tile_and_tiles_are_not_any_plan_units():
    def gate(names):
        g = G.Gate.__new__(G.Gate)
        g.error, g.listed, g.ent, g.rows, g.store, g.by_die = None, 0, {}, set(), set(), {}
        g.index = {("qwen_kvsys", n): dict(status="ARCHIVED-BOTH") for n in names}
        return g
    for names, ok in ((["kv_col"], False), (["kv_col", "kv_strip_e"], True)):
        ent = dict(die="qwen_kvsys", signed_types=dict(kv_hgi=["r"]), plan_types=dict(kv_hgi="kv_hgi_m"),
                   abutment_credited=dict(kv_hgi=["kv_col", "kv_strip_e"]), abutment_tiles=["kv_col", "kv_strip_e"])
        G.apply(dict(plans=dict(p=ent)), gate(names))
        assert ("kv_hgi" in ent["signed_types"]) is ok and ("kv_hgi" in ent["pending_archive_types"]) is not ok
        m = C.any_plan_members(dict(plans=dict(p=ent)), [("qwen_kvsys", n, "t") for n in names])
        assert not m["retired"] and not m["defer"]


def test_variant_suffix_record_credits_its_tile_but_not_plan_core_keys():
    # COL-TILES 12-05: the signed BFTILE export is named ot_s81_bftile__t1; the composition names the module ot_s81_bftile
    d = R.composition_doc("qwen_kvsys", read=lambda p: json.dumps(dict(schema="diecomp.composition.v1", types=dict(kv_hgi=dict(
        form="abutted", glue="none", tiles=[dict(module="ot_s81_bftile", count=2)])))))
    assert credit([rec("ot_s81_bftile__t1")], d)[1][0] == {"kv_hgi": ["ot_s81_bftile"]}
    assert not credit([rec("ot_s81_bftile__t1x")], d)[1][0] and not credit([rec("other_bftile__t1")], d)[1][0]
    assert not credit([rec("ot_s81_bftile__t1", contract="z")], R.composition_doc("qwen_kvsys", read=lambda p: json.dumps(dict(schema="diecomp.composition.v1", types=dict(kv_hgi=dict(
        form="abutted", glue="none", tiles=[dict(module="ot_s81_bftile", count=2, contract="abc")]))))))[1][0]
    assert "ot_s81_bftile" not in R.rec_keys(dict(name="ot_s81_bftile__t1", top=None))
