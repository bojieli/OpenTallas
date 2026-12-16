"""FLOW-NOADV-R2 11-20 (FABLE-FIX-HEAD-SERDES-R2): the S81 strip placement rules (sparse exit overflow, GPL overflow, HPWL ratio) apply to
the S81 die by exact name, never to s81_head / QC / KV."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gen_phys as G  # noqa: E402

ENV = ("OT_GPL_SPARSE_OVERFLOW", "OT_GPL_OVERFLOW", "OT_GPL_HPWL_RATIO")


def test_s81_strip_rules_are_s81_only(monkeypatch):
    for k in ENV:
        monkeypatch.delenv(k, raising=False)
    assert (G.gpl_sparse_overflow("s81"), G.gpl_overflow("s81"), G.gpl_hpwl_ratio("s81")) == (0.25, 0.2, 1.3)
    for die in ("s81_head", "qwen_compute", "qwen_kvsys", "hbm", "results", "", None):
        assert (G.gpl_sparse_overflow(die), G.gpl_overflow(die), G.gpl_hpwl_ratio(die)) == (None, None, None), die
    assert G.gpl_sparse_overflow_cfg("s81_head") == [] and G.gpl_sparse_overflow_cfg("s81") != []


def test_an_explicit_env_still_applies_to_any_die(monkeypatch):
    monkeypatch.setenv("OT_GPL_SPARSE_OVERFLOW", "0.3")
    monkeypatch.setenv("OT_GPL_OVERFLOW", "0.15")
    assert G.gpl_sparse_overflow("s81_head") == 0.3 and G.gpl_overflow("s81_head") == 0.15


def test_s81_sparse_exit_default_is_for_strip_leaves_only(monkeypatch):
    """FLOW-NOADV-R3 11-20: slice_station and the other non-leaf S81 types do not get the default sparse exit (place WNS -128 ps with it)"""
    monkeypatch.delenv("OT_GPL_SPARSE_OVERFLOW", raising=False)
    assert G.gpl_sparse_overflow("s81", "ot_s81sl_leaf__t75") == 0.25
    for tn in ("slice_station__t23", "ot_s81sl_kv_leaf__t5", "serdes__t13", "col_h9_r1__t1", "ot_s81_cfg7_seq_bfp"):
        assert G.gpl_sparse_overflow("s81", tn) is None, tn
        assert G.gpl_sparse_overflow_cfg("s81", tn) == []
    assert G.gpl_sparse_overflow("s81") == 0.25                                  # die rule without a type
    assert G.gpl_sparse_overflow("s81_head", "ot_s81sl_leaf__t75") is None
    monkeypatch.setenv("OT_GPL_SPARSE_OVERFLOW", "0.3")                          # an explicit value still reaches any type
    assert G.gpl_sparse_overflow("s81", "slice_station__t23") == 0.3


def test_sparse_spread_knobs_reach_config_mk(monkeypatch):
    """KV-STREET 11-29: face_flops.tcl reads OT_GPL_SPARSE_DENSITY / _PAD, so the generator must export them"""
    assert G.gpl_sparse_spread_cfg({}) == [] and G.gpl_sparse_spread_cfg({"OT_GPL_SPARSE_PAD": ""}) == []
    c = G.gpl_sparse_spread_cfg({"OT_GPL_SPARSE_DENSITY": "0.2", "OT_GPL_SPARSE_PAD": "2"})
    assert c[1:] == ["export OT_GPL_SPARSE_DENSITY = 0.2", "export OT_GPL_SPARSE_PAD = 2"]
    for bad in ("x", "-1", "nan", "inf"):
        try:
            G.gpl_sparse_spread_cfg({"OT_GPL_SPARSE_DENSITY": bad})
        except ValueError:
            continue
        raise AssertionError(bad)


def test_s81_leaf_routability_gpl_default(monkeypatch):
    """S81-ROWS-R2/LEAF 12-02: s81 leaf / kv_leaf kits export OT_GPL_SPARSE_UTIL = 0 (routability-driven GPL on at any utilisation);
    OT_GPL_SPARSE_UTIL=<n> restores the sparse rule; unset configurations for other types keep no line."""
    monkeypatch.delenv("OT_GPL_SPARSE_UTIL", raising=False)
    for tn in ("ot_s81sl_leaf__t70", "ot_s81sl_leaf__t35", "ot_s81sl_kv_leaf__t4"):
        assert G.gpl_sparse_util_cfg("s81", tn)[-1] == "export OT_GPL_SPARSE_UTIL = 0", tn
    for die, tn in (("s81", "slice_station__t23"), ("s81", "serdes__t13"), ("s81", "ot_s81_cfg7_seq_bfp"), ("s81", None),
                    ("s81_head", "ot_s81sl_leaf__t70"), ("qwen_kvsys", "ot_s81sl_leaf__t70"), ("hbm", "ot_s81sl_kv_leaf__t4"), (None, None)):
        assert G.gpl_sparse_util_cfg(die, tn) == [], (die, tn)
    assert G.gpl_sparse_util_cfg("s81", "ot_s81sl_leaf__t70", {"OT_GPL_SPARSE_UTIL": "0.05"})[-1] == "export OT_GPL_SPARSE_UTIL = 0.05"
    assert G.gpl_sparse_util_cfg("s81", "ot_s81sl_leaf__t70", {"OT_GPL_SPARSE_UTIL": " "})[-1] == "export OT_GPL_SPARSE_UTIL = 0"
    for die, tn in (("s81_head", "hd_host_e"), ("qwen_compute", "slw_fw_v3"), ("qwen_kvsys", "kv3_pv"),
                    ("s81", "slice_station__t23")):
        assert G.gpl_sparse_util_cfg(die, tn, {"OT_GPL_SPARSE_UTIL": "0.10"}) == ["export OT_GPL_SPARSE_UTIL = 0.10"]
        assert G.gpl_sparse_util_cfg(die, tn, {"OT_GPL_SPARSE_UTIL": " "}) == []
    for bad in ("x", "-1", "nan", "inf"):
        try:
            G.gpl_sparse_util_cfg("s81", "ot_s81sl_leaf__t70", {"OT_GPL_SPARSE_UTIL": bad})
        except ValueError:
            continue
        raise AssertionError(bad)


SVC_LO = ("svc_lo_dsdv_svc_rs__t1", "svc_lo_dsdv_svc_rs__t3", "svc_lo_dsdv_svc_rs__t5", "svc_lo_dsdv_svc_rs__t7",
          "svc_lo_dsdv_svc_rs_w__t1")
NOT_SVC_LO = ("svc_hi_dsdv_svc_rs__t1", "svc_lo_dsdv_svc_rs__t1_c", "svc_lo_dsdv_svc_qx__t1", "xsvc_lo_dsdv_svc_rs__t1",
              "slice_station__t23", "ot_s81sl_kv_leaf__t5")


ON = {"OT_GPL_SVC_LO_RECIPE": "1"}


def test_svc_lo_class_recipe_is_off_by_default(monkeypatch):
    """AGENTS.md:57 (COORD 12-16, reversing the earlier class-default instruction after #79's review): the recipe is OPT-IN, off by
    default, until one matched unit on it reaches routed export + DRC 0 + timing pass.  Unset -> every kit byte-identical."""
    for k in ("OT_GPL_SPARSE_OVERFLOW", "OT_GPL_SPARSE_UTIL", "OT_GPL_SVC_LO_RECIPE"):
        monkeypatch.delenv(k, raising=False)
    for tn in SVC_LO:
        assert G.gpl_svc_lo_recipe_on({}) is False and G.gpl_svc_lo_recipe("s81", tn, {}) is False, tn
        assert G.gpl_sparse_overflow("s81", tn, {}) is None, tn
        assert G.gpl_sparse_overflow_cfg("s81", tn, env={}) == [], tn
        assert G.gpl_sparse_util_cfg("s81", tn, {}) == [], tn
    for off in ("", " ", "0", "off", "false", "no"):                          # only a true value opts in
        assert G.gpl_svc_lo_recipe_on({"OT_GPL_SVC_LO_RECIPE": off}) is False, off
    for on in ("1", "true", "on", "yes", "YES"):
        assert G.gpl_svc_lo_recipe_on({"OT_GPL_SVC_LO_RECIPE": on}) is True, on


def test_svc_lo_class_recipe_is_sparse_exit(monkeypatch):
    """S81-SVC-HPWL-CLASS 12-16 (COORD): opted in with OT_GPL_SVC_LO_RECIPE=1, the s81 svc_lo dsdv service types (movable util 6.8-7.4 %)
    get the sparse rule at 0.10 and the sparse exit 0.25 -- on arm B (no exit) t1 VID1 diverged in the late Nesterov phase
    (PLACE-HPWL 4.04 x) and t5 lost +27 %."""
    for k in ("OT_GPL_SPARSE_OVERFLOW", "OT_GPL_SPARSE_UTIL"):
        monkeypatch.delenv(k, raising=False)
    monkeypatch.setenv("OT_GPL_SVC_LO_RECIPE", "1")
    for tn in SVC_LO:
        assert G.gpl_sparse_overflow("s81", tn) == 0.25, tn
        cfg = G.gpl_sparse_overflow_cfg("s81", tn)
        assert cfg[-1] == "export OT_GPL_SPARSE_OVERFLOW = 0.25" and cfg[0].startswith("# SVC-LO CLASS RECIPE"), (tn, cfg)
        u = G.gpl_sparse_util_cfg("s81", tn, ON)
        assert u[0].startswith("# SVC-LO CLASS SPARSE RULE"), (tn, u)
        assert "export OT_GPL_SPARSE_UTIL = 0.10" in u and u[-1] == "export OT_GPL_RECIPE = svc_lo_sparse_exit", (tn, u)
        assert not any(ln.startswith("export GPL_TIMING_DRIVEN") for ln in cfg + u), tn     # timing-driven GPL kept
    for tn in NOT_SVC_LO:
        assert G.gpl_sparse_overflow("s81", tn) is None, tn
        assert all("SVC-LO" not in ln and "OT_GPL_RECIPE" not in ln for ln in G.gpl_sparse_util_cfg("s81", tn, ON)), tn
    for die in ("s81_head", "qwen_kvsys", "hbm", None):                       # the class is die s81 only
        assert G.gpl_sparse_overflow(die, "svc_lo_dsdv_svc_rs__t1") is None, die
        assert G.gpl_sparse_util_cfg(die, "svc_lo_dsdv_svc_rs__t1", ON) == [], die


def test_svc_lo_class_recipe_yields_to_the_gen_env(monkeypatch):
    """an explicit OT_GPL_SPARSE_UTIL / OT_GPL_SPARSE_OVERFLOW still wins over the opt-in (0 turns either off); the class recipe is named
    (config comment, OT_GPL_RECIPE) only while the WHOLE recipe is in effect and the kit is not --gpl-plain (code review 12-16)"""
    monkeypatch.delenv("OT_GPL_SPARSE_OVERFLOW", raising=False)
    monkeypatch.setenv("OT_GPL_SVC_LO_RECIPE", "1")
    tn = "svc_lo_dsdv_svc_rs__t5"
    assert G.gpl_sparse_util_cfg("s81", tn, dict(ON, OT_GPL_SPARSE_UTIL="0.08")) == ["export OT_GPL_SPARSE_UTIL = 0.08"]
    assert G.gpl_sparse_util_cfg("s81", tn, dict(ON, OT_GPL_SPARSE_UTIL="0")) == ["export OT_GPL_SPARSE_UTIL = 0"]
    assert G.gpl_sparse_util_cfg("s81", tn, dict(ON, OT_GPL_SPARSE_UTIL=" "))[-1] == "export OT_GPL_RECIPE = svc_lo_sparse_exit"
    monkeypatch.setenv("OT_GPL_SPARSE_UTIL", "0")                                # LOCAL-DENSITY auto-fix: rule off -> exit stays, no recipe text
    assert G.gpl_sparse_overflow_cfg("s81", tn)[0].startswith("# SPARSE EXIT (FABLE-FIX-S81-STRIP)")
    monkeypatch.delenv("OT_GPL_SPARSE_UTIL")
    plain_u = G.gpl_sparse_util_cfg("s81", tn, ON, gpl_plain=True)
    plain_o = G.gpl_sparse_overflow_cfg("s81", tn, gpl_plain=True, env=ON)
    assert "export OT_GPL_SPARSE_UTIL = 0.10" in plain_u and not any("OT_GPL_RECIPE" in ln for ln in plain_u), plain_u
    assert plain_o[0].startswith("# SPARSE EXIT (FABLE-FIX-S81-STRIP)") and plain_o[-1] == "export OT_GPL_SPARSE_OVERFLOW = 0.25", plain_o
    assert G.gpl_sparse_overflow("s81", tn, dict(ON, OT_GPL_SPARSE_OVERFLOW="0")) is None
    u = G.gpl_sparse_util_cfg("s81", tn, dict(ON, OT_GPL_SPARSE_OVERFLOW="0"))   # exit off: threshold stays, recipe not named
    assert "export OT_GPL_SPARSE_UTIL = 0.10" in u and not any("OT_GPL_RECIPE" in ln for ln in u), u
    monkeypatch.setenv("OT_GPL_SPARSE_OVERFLOW", "0.3")
    assert G.gpl_sparse_overflow_cfg("s81", tn) == [
        "# SPARSE EXIT (FABLE-FIX-S81-STRIP): a sparse kit leaves global placement at overflow 0.3, before the die-scale drift",
        "export OT_GPL_SPARSE_OVERFLOW = 0.3"]
