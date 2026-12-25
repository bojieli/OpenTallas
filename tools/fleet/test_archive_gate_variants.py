"""FLOW-FLEET-R2 X1: a module whose variants were exported as <module>_<tag>__<rest> is archived (4 attn_tr_x designs sat in pending_archive)."""
import json, pathlib, sys, time
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import archive_gate as AG   # noqa: E402

HEAD = "die\telement\tkind\trecord\tdb\trtx_db\tsize\tsha256\tpack\tmeta\tstatus\tsrc\n"


def gate(tmp_path, rows):
    p = tmp_path / "idx.json"
    p.write_text(json.dumps({"agidock": [], "agidock_listed": time.time(), "agidock_index_tsv": HEAD + "".join(rows)}))
    return AG.Gate(listing=str(p), store=str(tmp_path / "nostore"))


def row(el, status="RTX-FULL-AGI-META"):
    return "s81\t%s\tc\tr\t\t\t1\tx\t\t\t%s\t\n" % (el, status)


def test_variant_element_archives_its_module(tmp_path):
    g = gate(tmp_path, [row("ot_hdc_v41x_attn_tr_x_xoff0__h8_1119")])
    ok, miss = g.check("s81", ["ot_hdc_v41x_attn_tr_x", "ot_hdc_v41x_attn_tr_x#60.48x259.2/8ef509b60c09476d"])
    assert ok and "variant ot_hdc_v41x_attn_tr_x_xoff0__h8_1119" in ok and miss is None


def test_longer_module_name_is_not_a_variant(tmp_path):
    g = gate(tmp_path, [row("ot_s81_cfg7_seq_bfp"), row("ot_s81_su_smc__h259")])
    assert g.check("s81", ["ot_s81_cfg7_seq"])[0] is None and g.check("s81", ["ot_s81_su_sm"])[0] is None


def test_unarchived_variant_status_does_not_count(tmp_path):
    g = gate(tmp_path, [row("m_x__y", status="NO-DB")])
    assert g.check("s81", ["m"])[0] is None


def test_variant_of():
    assert AG.variant_of("m", "m_a__b") and AG.variant_of("m", "m_a1__b_c") and not AG.variant_of("m", "m_a") and not AG.variant_of("m", "mm_a__b")


# COUNT-LOSS 12-23: sle_st_a_v1__cl989804f6__cl18eece69 fell to pending_archive when a later INDEX row of the same die + element (a DRC-NOT-RUN control
# record of the same database whose archive folder held only odb + sdc) replaced the counted row.
def irow(el, status, src="", rec="r"):
    return "qwen_compute\t%s\tt\t%s\t\t\t1\tx\t\t\t%s\t%s\n" % (el, rec, status, src)


COUNTED = irow("sle_x", "RTX-FULL-AGI-META", "AUTO-EXPORT SIGNED TT -7.01", "e88")


def test_a_later_incomplete_row_does_not_displace_the_counted_one(tmp_path):
    g = gate(tmp_path, [COUNTED, irow("sle_x", "NO-DB", "AUTO-EXPORT TIER-ROUTED[router DRC 0, DRC-NOT-RUN]", "dd1")])
    assert g.check("qwen_compute", ["sle_x"])[0]


def test_a_later_control_row_does_not_displace_the_counted_one(tmp_path):
    g = gate(tmp_path, [COUNTED, irow("sle_x", "ARCHIVED-STREAM", "AUTO-EXPORT TIER-ROUTED[router DRC 0, NOT signed off, DRC-NOT-RUN] SIGNED", "dd1")])
    assert g.index[("qwen_compute", "sle_x")]["record"] == "e88"


def test_a_later_complete_signed_row_replaces_the_counted_one(tmp_path):
    g = gate(tmp_path, [COUNTED, irow("sle_x", "ARCHIVED-BOTH", "AUTO-EXPORT SIGNED TT 59.27", "dd1")])
    assert g.index[("qwen_compute", "sle_x")]["record"] == "dd1"


def test_an_incomplete_first_row_is_still_not_counted(tmp_path):
    g = gate(tmp_path, [irow("sle_x", "NO-DB", "AUTO-EXPORT SIGNED", "e88")])
    assert g.check("qwen_compute", ["sle_x"])[0] is None
