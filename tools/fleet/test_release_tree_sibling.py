"""GATE-HOLES 12-05: a record that names plan type A never credits type B just because both bind one module."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import release_tree_plan as R  # noqa: E402

TM = dict(sle_fe_v2="qfd_qc_sle_fe", sle_fe_v3="qfd_qc_sle_fe", cbf_q01="qfd_qc_cb_f_q01", cbf_q01_s2="qfd_qc_cb_f_q01",
          lone="qfd_lone")


def keys(name, top):
    return R.rec_keys(dict(name=name, top=top))


def test_record_naming_a_sibling_does_not_sign_this_type():
    ks = keys("dp_sle_fe_v3", "qfd_qc_sle_fe")
    assert R.sibling_signed("sle_fe_v2", ks, TM) == "sle_fe_v3"
    assert R.sibling_signed("sle_fe_v3", ks, TM) is None
    ks = keys("dp_cbf_q01", "qfd_qc_cb_f_q01")
    assert R.sibling_signed("cbf_q01_s2", ks, TM) == "cbf_q01"
    assert R.sibling_signed("cbf_q01", ks, TM) is None


def test_record_naming_no_plan_type_still_credits_the_module():
    ks = keys("dp_qfd_qc_sle_fe", "qfd_qc_sle_fe")
    assert R.sibling_signed("sle_fe_v2", ks, TM) is None and R.sibling_signed("sle_fe_v3", ks, TM) is None
    assert R.sibling_signed("lone", keys("dp_other", "qfd_lone"), TM) is None


def test_digest_ledger_cannot_bring_a_refused_ref_back():
    ref = "h:/k/sle_fe_v3/signoff.json"
    led = dict(qwen_compute=dict(b2=dict(type="sle_fe_v2", refs=[ref + " SIGNED-NO-TAG"], plan_sha="x")))
    signed = {}
    assert R.digest_keep("qwen_compute", dict(sle_fe_v2="b2"), signed, led, {ref}, denied=dict(sle_fe_v2={ref})) == {}
    assert signed == {}
    assert "sle_fe_v2" in R.digest_keep("qwen_compute", dict(sle_fe_v2="b2"), signed, led, {ref})
