"""COL-TILES 12-05 (COORD ruling): a tile counts by stage contract + abstract LEF sha, never by module name alone."""
import json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "diecomp"))
import release_tree_plan as R  # noqa: E402
import tile_contract as T  # noqa: E402

H9 = T.contract_of("ot_s81_bftile", "h9_r2", T.FORMS["ot_s81_bftile"]["h9_r2"])
H10 = T.contract_of("ot_s81_bftile", "h10_r2", T.FORMS["ot_s81_bftile"]["h10_r2"])
LEF9 = "46578105a036d379a3e4e781fa34203def344f217878fa65184c17e1fc426673"
LEF10 = "10" * 32
GOOD = "b21c20c8ed57e04abda49650a7515eec46d9043bde65ea25d488ace2d925934a"
HELD_A = "53353ce65a1b55321f5d48cc90d769a4c8a1819b91540f71e013e43649cb1f01"
HELD_B = "a9532e99500a" + "0" * 52
ROWS = [dict(die="s81", module="ot_s81_bftile", rec=GOOD, contract=H9, lef_sha256=LEF9, odb_sha256="o", export="/x")]


def rec(sha, path="/k/%s/signoff/signoff.json", **kw):
    return dict(dict(scan_host="epyc7", path=path % sha[:8] if "%s" in path else path, name="ot_s81_bftile__t1", top=None, generated="2026-12-05T10:%s:00" % sha[:2], mgd_need=sha), **kw)


def comp(contract, lef):
    ent = dict(form="abutted", glue="none", tiles=[dict(module="ot_s81_bftile", count=1, contract=contract, lef_sha256=lef)])
    return R.composition_doc("s81", read=lambda p: json.dumps(dict(schema="diecomp.composition.v1", types=dict(t=ent))))


def credit(recs, doc, rows=ROWS):
    st = {}
    return R.abutment_credit("s81", st, dict(t="t_m"), doc, recs, {}, contract_rows=rows)[:2]


def test_distinct_contracts():
    assert H9 != H10 and len(H9) == 64


def test_h9_form_credits_h9_type_only():
    assert credit([rec(GOOD)], comp(H9, LEF9))[0] == {"t": ["ot_s81_bftile"]}
    cred, waiting = credit([rec(GOOD)], comp(H10, LEF9))          # h10_r2 type, h9 record
    assert not cred and "t" in waiting
    assert not credit([rec(GOOD)], comp(H9, LEF10))[0]            # same stage contract, other abstract LEF
    assert not credit([rec(GOOD)], comp(H9, LEF9), rows=[])[0]    # record bound to no contract


def test_composition_without_contract_or_lef_never_credits_in_s81():
    for c, l in ((None, None), (H9, None), (None, LEF9)):
        cred, waiting = credit([rec(GOOD)], comp(c, l))
        assert not cred and "no stage contract" in waiting["t"][0]


def test_held_records_do_not_credit_even_with_a_matching_contract():
    # the two real HOLD rows of lanes/COUNT-DO-NOT-COUNT.tsv, and a FAIL merged-DRC row, applied by the counter's own filters
    ra = rec(HELD_A, "/srv/opentallas-scratch2/claude/REDESIGN-COL/bftile/gen3/ot_s81_bftile__t1/signoff/signoff.json", odb_sha="aa" * 32)
    rb = rec(HELD_B, "/srv/opentallas-scratch2/claude/COL-BFT/s1bld/ot_s81_bftile__t1/signoff/signoff.json")
    rows = [dict(host="epyc7", dir=d, state="HOLD", reason="KNOWN-DEFECT[C-MERGED-DRC]: x", date="12-05") for d in (
        "/srv/opentallas-scratch2/claude/REDESIGN-COL/bftile/gen3/ot_s81_bftile__t1/signoff/", "/srv/opentallas-scratch2/claude/COL-BFT/s1bld/ot_s81_bftile__t1/signoff/")]
    crows = ROWS + [dict(die="s81", module="ot_s81_bftile", rec=HELD_A, contract=H9, lef_sha256=LEF9, odb_sha256="o", export="/x"), dict(die="s81", module="ot_s81_bftile", rec=HELD_B, contract=H9, lef_sha256=LEF9, odb_sha256="o", export="/x")]
    assert len(credit([ra, rb], comp(H9, LEF9), crows)[0]) == 1      # without the counter's filters the contract alone would credit
    kept, held = R.split_dnc([ra, rb], rows)
    assert not kept and len(held) == 2
    assert not credit(kept, comp(H9, LEF9), crows)[0]
    kept, gone = R.split_mgd([ra], set(), {"aa" * 32})              # FAIL row of the ODB
    assert not kept and not credit(kept, comp(H9, LEF9), crows)[0]
    kept, held = R.split_dnc([rec(GOOD), ra, rb], rows)
    assert [k["mgd_need"] for k in kept] == [GOOD] and credit(kept, comp(H9, LEF9), crows)[0]


def test_a_bound_record_without_an_exported_record_does_not_credit():
    # OWNER 12-06: contract + LEF + record id match, but the row carries no odb sha / export path
    bare = [dict(r, odb_sha256="", export="") for r in ROWS]
    assert credit([rec(GOOD)], comp(H9, LEF9), bare)[0] == {}
    assert credit([rec(GOOD)], comp(H9, LEF9))[0] == {"t": ["ot_s81_bftile"]}
