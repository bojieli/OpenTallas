"""One record-key rule for every tool (tools/fleet/record_keys.py): the counter, ownership, auto_resign and core_shape
give the same keys for every record shape, including the top-less run names (_synth<N>, _mif<N>[_synth<M>])."""
import importlib.util, pathlib, sys

T = pathlib.Path(__file__).resolve().parent.parent
for d in ("fleet", "autopilot", "die_plan"):
    if str(T / d) not in sys.path:
        sys.path.append(str(T / d))


def _load(name, rel):
    spec = importlib.util.spec_from_file_location(name, str(T / rel))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


rtp = _load("rtp_rk", "fleet/release_tree_plan.py")
own = _load("own_rk", "autopilot/ownership.py")
ar = _load("ar_rk", "autopilot/auto_resign.py")
cs = _load("cs_rk", "die_plan/core_shape.py")

# (top, name) -> expected keys
CASES = [
    (None, "kq_qfd_dv_s8_crh_rp1_mif1", {"kq_qfd_dv_s8_crh_rp1_mif1", "qfd_dv_s8_crh_rp1"}),
    (None, "kq_qfd_dv_s8_crh_rp1_mif1_synth0", {"kq_qfd_dv_s8_crh_rp1_mif1_synth0", "qfd_dv_s8_crh_rp1_mif1", "qfd_dv_s8_crh_rp1"}),
    (None, "kq_sta_region_nb0_synth0", {"kq_sta_region_nb0_synth0", "sta_region_nb0"}),
    (None, "kq_qfd_dv_s8_station_tail1_synth3", {"kq_qfd_dv_s8_station_tail1_synth3", "qfd_dv_s8_station_tail1"}),
    ("other_top", "kq_some_mod_synth0", {"other_top", "kq_some_mod_synth0"}),
    ("other_top", "kq_qfd_dv_s8_crh_rp1_mif1", {"other_top", "kq_qfd_dv_s8_crh_rp1_mif1"}),
    (None, "kq_qfd_dv_s8_crh_rp1_f4a_m0", {"kq_qfd_dv_s8_crh_rp1_f4a_m0"}),
    (None, "kqq_x_synth0", {"kqq_x_synth0"}),
    (None, "dp_kv3_phy", {"dp_kv3_phy", "kv3_phy"}),
    (None, "kr_hd_mesh_r2", {"kr_hd_mesh_r2", "hd_mesh_r2", "hd_mesh"}),
    ("qfd_dv_s8x_btab", "codex_btab_mif1_1847", {"qfd_dv_s8x_btab", "codex_btab_mif1_1847"}),
    (None, "plain", {"plain"}),
    (None, None, set()),
]


def test_counter_keys():
    for top, name, want in CASES:
        assert set(rtp.rec_keys(dict(top=top, name=name))) == want, (top, name)


def test_ownership_matches_counter():
    for top, name, want in CASES:
        assert set(own.rec_keys(dict(top=top, name=name))) == want, (top, name)


def test_auto_resign_matches_counter():
    for top, name, want in CASES:
        assert set(ar.rec_keys(name, top)) == want, (top, name)


def test_core_shape_matches_counter():
    for top, name, want in CASES:
        assert set(cs.rec_keys(top, name)) == want, (top, name)


def test_one_rule():
    # the three tools use the counter's module, not a copy
    import record_keys
    for m in (own, ar, cs):
        assert m.RK.rec_keys is record_keys.rec_keys or m.RK.__file__ == record_keys.__file__
    assert rtp.record_keys.__file__ == record_keys.__file__
