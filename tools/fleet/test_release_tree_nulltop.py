"""A record with no face_guard top is matched by its kit run name k<x>_<module>_synth<N> (EXPLORER-FABLE-1 11-14)."""
import importlib.util, pathlib
spec = importlib.util.spec_from_file_location("rtp", str(pathlib.Path(__file__).with_name("release_tree_plan.py"))); rtp = importlib.util.module_from_spec(spec); spec.loader.exec_module(rtp)


def test_null_top_run_name_maps_to_module():
    assert "sta_region_nb0" in rtp.rec_keys(dict(top=None, name="kq_sta_region_nb0_synth0"))
    assert "qfd_dv_s8_station_tail1" in rtp.rec_keys(dict(top=None, name="kq_qfd_dv_s8_station_tail1_synth0"))


def test_named_top_is_not_overridden():
    ks = rtp.rec_keys(dict(top="other_top", name="kq_some_mod_synth0"))
    assert "other_top" in ks and "some_mod" not in ks


def test_null_top_mif_run_name_maps_to_module():
    # SIGN-QC-HEAD-R2 12-15: store record b3ceccd8febb (counted db a6f9421e0a6d) has top None and this name
    ks = rtp.rec_keys(dict(top=None, name="kq_qfd_dv_s8_crh_rp1_mif1"))
    assert ks == frozenset({"kq_qfd_dv_s8_crh_rp1_mif1", "qfd_dv_s8_crh_rp1"})
    assert "x" in rtp.rec_keys(dict(top=None, name="kq_x_mif12"))
    # the kit run of a MIF build (k<x>_<module>_mif<N>_synth<M>) links to the module too, not only to <module>_mif<N>
    assert "qfd_dv_s8_crh_rp1" in rtp.rec_keys(dict(top=None, name="kq_qfd_dv_s8_crh_rp1_mif1_synth0"))


def test_mif_key_is_exact_module_only():
    # the hard-core loop credits m iff m in rec_keys(r): one exact module, never a prefix / suffix of it
    cores = ["qfd_dv_s8_crh_rp1", "qfd_dv_s8_crh_rp", "qfd_dv_s8_crh_rp10", "dv_s8_crh_rp1", "s8_crh_rp1", "crh_rp1", "qfd_dv_s8_crh"]
    ks = rtp.rec_keys(dict(top=None, name="kq_qfd_dv_s8_crh_rp1_mif1"))
    assert [m for m in cores if m in ks] == ["qfd_dv_s8_crh_rp1"]


def test_mif_near_misses_gain_no_module_key():
    for name in ("kq_qfd_dv_s8_crh_rp1_f4a_m0", "kq_qfd_dv_s8_crh_rp1_f62",   # the MIF=0 builds of the same core
                 "kq_qfd_dv_s8_crh_rp1_mif", "kq_qfd_dv_s8_crh_rp1_mifA", "kq_qfd_dv_s8_crh_rp1_mif1_eco",
                 "kqq_qfd_dv_s8_crh_rp1_mif1", "q_qfd_dv_s8_crh_rp1_mif1", "xq_qfd_dv_s8_crh_rp1_mif1", "kq__mif1",
                 "qfd_dv_s8_crh_rp1_mif1"):
        assert rtp.rec_keys(dict(top=None, name=name)) == frozenset({name}), name
    # the existing store records named *_mif1_* that carry a top keep their keys
    assert rtp.rec_keys(dict(top="qfd_dv_s8x_btab", name="codex_btab_mif1_1847")) == frozenset({"qfd_dv_s8x_btab", "codex_btab_mif1_1847"})


def test_mif_named_top_is_not_overridden():
    ks = rtp.rec_keys(dict(top="other_top", name="kq_qfd_dv_s8_crh_rp1_mif1"))
    assert ks == frozenset({"other_top", "kq_qfd_dv_s8_crh_rp1_mif1"})


def test_other_names_unchanged():
    assert rtp.rec_keys(dict(top=None, name="dp_kv3_phy")) == frozenset({"dp_kv3_phy", "kv3_phy"})
    assert "plain" in rtp.rec_keys(dict(top=None, name="plain")) and len(rtp.rec_keys(dict(top=None, name="plain"))) == 1
