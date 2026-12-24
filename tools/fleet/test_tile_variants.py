"""COL-TILES 12-06 (COORD): per-variant tile contracts (ETILE positions are different designs)."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import release_tree_plan as R  # noqa: E402

C0, C1, L0, L1 = "c0" * 32, "c1" * 32, "a0" * 32, "a1" * 32
S0, S1 = "5" * 64, "6" * 64
ROWS = [dict(die="s81", module="ot_s81_etile__t1", rec=S0, contract=C0, lef_sha256=L0, odb_sha256="o", export="/x"),
        dict(die="s81", module="ot_s81_etile__t2", rec=S1, contract=C1, lef_sha256=L1, odb_sha256="o", export="/x")]


def rec(name, sha):
    return dict(scan_host="epyc7", path="/k/%s/signoff/signoff.json" % name, name=name, top=None, generated="2026-12-06T10:00:00", mgd_need=sha)


def comp(variants, count=4):
    t = dict(module="ot_s81_etile", count=count, contract=None, lef_sha256=None)
    if variants is not None: t["variants"] = variants
    ent = dict(form="abutted", glue="none", tiles=[t])
    return R.composition_doc("s81", read=lambda p: json.dumps(dict(schema="diecomp.composition.v1", types=dict(t=ent))))


def credit(recs, doc, rows=ROWS):
    return R.abutment_credit("s81", {}, dict(t="t_m"), doc, recs, {}, contract_rows=rows)[:2]


V = [dict(module="ot_s81_etile__t1", count=3, contract=C0, lef_sha256=L0), dict(module="ot_s81_etile__t2", count=1, contract=C1, lef_sha256=L1)]


def test_every_variant_needs_its_own_record():
    assert credit([rec("ot_s81_etile__t1", S0), rec("ot_s81_etile__t2", S1)], comp(V))[0] == {"t": ["ot_s81_etile"]}
    cred, waiting = credit([rec("ot_s81_etile__t1", S0)], comp(V))
    assert not cred and "ot_s81_etile__t2 not signed off" in waiting["t"][0]


def test_one_variants_record_never_credits_another_variant():
    # the t1 record presented for the t2 slot (same sha row would be needed AND the exact name): no credit
    v2 = [dict(module="ot_s81_etile__t1", count=2, contract=C0, lef_sha256=L0), dict(module="ot_s81_etile__t2", count=2, contract=C1, lef_sha256=L1)]
    assert not credit([rec("ot_s81_etile__t1", S0)], comp(v2))[0]
    assert not credit([rec("ot_s81_etile__t1", S0), rec("ot_s81_etile__t2", S0)], comp(v2))[0]   # t2 named record bound to the t1 sha: row mismatch


def test_variant_counts_must_add_up_and_contract_is_required():
    assert not credit([rec("ot_s81_etile__t1", S0), rec("ot_s81_etile__t2", S1)], comp(V, count=5))[0]
    nov = [dict(V[0], contract=None), V[1]]
    cred, waiting = credit([rec("ot_s81_etile__t1", S0), rec("ot_s81_etile__t2", S1)], comp(nov))
    assert not cred and "no stage contract" in waiting["t"][0]


def test_tiles_without_variants_unchanged():
    d = R.composition_doc("s81", read=lambda p: json.dumps(dict(schema="diecomp.composition.v1", types=dict(t=dict(form="abutted", glue="none",
        tiles=[dict(module="ot_s81_etile", count=1, contract=C0, lef_sha256=L0)])))))
    assert credit([rec("ot_s81_etile__t1", S0)], d, rows=[dict(die="s81", module="ot_s81_etile", rec=S0, contract=C0, lef_sha256=L0, odb_sha256="o", export="/x")])[0] == {"t": ["ot_s81_etile"]}
