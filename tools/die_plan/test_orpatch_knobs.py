"""TOOL-ORPATCH 11-28: gen env knobs of the patched OpenROAD image (gen_phys.orpatch_lines / write_orfs_image, the run_kit.sh
ORPATCH block and the grt_pre.tcl P3 hook).  Mutation controls: knob without image, bad values, malformed tag."""
import tempfile
from pathlib import Path

import pytest

import gen_phys as GP

HERE = Path(__file__).resolve().parent
IMG = {"OT_KIT_ORFS_IMAGE": "openroad/orfs:asap7lock-ot1"}


def test_unset_is_stock():
    """ROUTER-DEFAULT-1206: unset is no longer stock (the ot6 router is the default); OT_ORPATCH_PROFILE=stock is."""
    STOCK = {"OT_ORPATCH_PROFILE": "stock"}
    assert GP.orpatch_lines(STOCK) == []
    with tempfile.TemporaryDirectory() as d:
        assert GP.write_orfs_image(d, STOCK) is None
        assert not (Path(d) / "orfs_image").exists()


def test_lines():
    out = GP.orpatch_lines({**IMG, "OT_GRT_NET_LAYERS": "150 M6-M8", "OT_GPL_TD_OVERFLOW": "top"})
    assert "export OT_GRT_NET_LAYERS = 150 M6-M8" in out
    assert "export OT_GPL_TD_OVERFLOW = top" in out
    assert "export OT_GRT_NET_LAYERS = 100 M6-M7 5000" in GP.orpatch_lines({**IMG, "OT_GRT_NET_LAYERS": " 100  M6-M7 5000 "})


@pytest.mark.parametrize("env", [
    {"OT_GRT_NET_LAYERS": "150 M6-M8"},                       # no image: the stock binary has no command
    {"OT_GPL_TD_OVERFLOW": "top"},                            # no image: the stock binary ignores the env var
    {**IMG, "OT_GRT_NET_LAYERS": "150"},
    {**IMG, "OT_GRT_NET_LAYERS": "0 M6-M8"},
    {**IMG, "OT_GRT_NET_LAYERS": "150 M8-M6"},
    {**IMG, "OT_GRT_NET_LAYERS": "150 m6-m8"},
    {**IMG, "OT_GRT_NET_LAYERS": "150 M6-M8 0"},
    {**IMG, "OT_GPL_TD_OVERFLOW": "average"},
])
def test_bad_values_refused(env):
    with pytest.raises(SystemExit):
        GP.orpatch_lines(env)


def test_image_file():
    with tempfile.TemporaryDirectory() as d:
        assert GP.write_orfs_image(d, IMG) == IMG["OT_KIT_ORFS_IMAGE"]
        assert (Path(d) / "orfs_image").read_text() == IMG["OT_KIT_ORFS_IMAGE"] + "\n"
        for bad in ("asap7lock", "openroad/orfs:", "x y:z", "Openroad/orfs:ot1"):
            with pytest.raises(ValueError):
                GP.write_orfs_image(d, {"OT_KIT_ORFS_IMAGE": bad})


def test_runner_block():
    r = GP.RUN_KIT
    i, j = r.index("OIMG=${OT_KIT_ORFS_IMAGE:-$(head -1 \"$K/orfs_image\""), r.index("echo \"ORPATCH image $OIMG $OID\"")
    assert r.index("GRTM mode $GRTM image") < i < j            # after the GRTM block: replaces the grtoff image too
    blk = r[i:j]
    assert "GIMAGE=$OIMG" in blk and "FAIL_PREFLOOR patched image" in blk and "IMAGE=$OIMG" not in blk.replace("GIMAGE=$OIMG", "")


def test_grt_pre_hook():
    t = (HERE / "grt_pre.tcl").read_text()
    k = t.index("OT_GRT_NET_LAYERS")
    assert "info commands set_net_routing_layers" in t[k:k + 900]
    assert t.index("vclk_corner.tcl") < k


IMG2 = {"OT_KIT_ORFS_IMAGE": "openroad/orfs:asap7lock-ot2", "OT_GRT_NET_LAYERS": "100 M6-M8"}


def test_ot2_lines():
    out = GP.orpatch_lines({**IMG2, "OT_GRT_NET_LAYERS_SOFT": "1", "OT_GRT_NET_LAYERS_BUDGET": "0.3", "OT_EST_NET_LAYERS": "1",
                            "OT_RSZ_DNT_SKIP": "1", "OT_RSZ_BLOCKAGE_AWARE": "1", "OT_RSZ_BLOCKAGE_HALO_UM": "2"})
    for v in ("OT_GRT_NET_LAYERS_SOFT = 1", "OT_GRT_NET_LAYERS_BUDGET = 0.3", "OT_EST_NET_LAYERS = 1", "OT_RSZ_DNT_SKIP = 1",
              "OT_RSZ_BLOCKAGE_AWARE = 1", "OT_RSZ_BLOCKAGE_HALO_UM = 2"):
        assert f"export {v}" in out
    # rsz knobs stand alone (no layer promotion needed)
    assert "export OT_RSZ_DNT_SKIP = 1" in GP.orpatch_lines({"OT_KIT_ORFS_IMAGE": "openroad/orfs:asap7lock-ot2", "OT_RSZ_DNT_SKIP": "1"})


@pytest.mark.parametrize("env", [
    {"OT_RSZ_DNT_SKIP": "1"},                                            # no image
    {**IMG2, "OT_GRT_NET_LAYERS_BUDGET": "1.5"},                         # over 1
    {**IMG2, "OT_GRT_NET_LAYERS_BUDGET": "0"},                           # zero
    {**IMG2, "OT_GRT_NET_LAYERS_SOFT": "yes"},
    {**IMG2, "OT_RSZ_DNT_SKIP": "2"},
    {"OT_KIT_ORFS_IMAGE": "openroad/orfs:asap7lock-ot2", "OT_GRT_NET_LAYERS_SOFT": "1"},   # soft without a promotion
    {"OT_KIT_ORFS_IMAGE": "openroad/orfs:asap7lock-ot2", "OT_EST_NET_LAYERS": "1"},
])
def test_ot2_bad_values_refused(env):
    with pytest.raises(SystemExit):
        GP.orpatch_lines(env)


def test_grt_pre_budget_hook():
    t = (HERE / "grt_pre.tcl").read_text()
    k = t.index("OT_GRT_NET_LAYERS_BUDGET")
    assert "-budget" in t[k:k + 300] and t.index("set ot_p3_args") < k < t.index("promoted [set_net_routing_layers")


def test_bare_orpatch_tag_normalised():
    """KV-STREET 11-29 probe died at gen on OT_KIT_ORFS_IMAGE='asap7lock-ot1': the bare TOOL-ORPATCH tag means openroad/orfs:<tag>"""
    with tempfile.TemporaryDirectory() as d:
        assert GP.write_orfs_image(d, {"OT_KIT_ORFS_IMAGE": "asap7lock-ot1"}) == "openroad/orfs:asap7lock-ot1"
        assert (Path(d) / "orfs_image").read_text() == "openroad/orfs:asap7lock-ot1\n"
        with pytest.raises(ValueError):
            GP.write_orfs_image(d, {"OT_KIT_ORFS_IMAGE": "asap7lock"})   # a bare non-ORPATCH tag is still refused


O2 = {"OT_EST_NET_LAYERS": "1", "OT_GRT_NET_LAYERS": "100 M6-M8", "OT_GRT_NET_LAYERS_BUDGET": "0.3"}


def test_o2_post_gpl_off_is_stock():
    assert GP.orpatch_post_gpl_lines(["export POST_GLOBAL_PLACE_TCL = /work/a.tcl"], None, {}) == []


def test_o2_post_gpl_chains_previous_hook():
    with tempfile.TemporaryDirectory() as d:
        cfg = ["export POST_GLOBAL_PLACE_TCL = /work/a.tcl", "export POST_GLOBAL_PLACE_TCL = /work/b.tcl"]
        out = GP.orpatch_post_gpl_lines(cfg, d, O2)
        assert "export OT_ORPATCH_PREV_POST_GPL = /work/b.tcl" in out      # the effective (last) hook runs first
        assert out[-1] == "export POST_GLOBAL_PLACE_TCL = /work/orpatch_post_gpl.tcl"
        assert (Path(d) / "orpatch_post_gpl.tcl").is_file()


def test_o2_post_gpl_override_wins():
    cfg = ["override export POST_GLOBAL_PLACE_TCL = /work/o.tcl", "export POST_GLOBAL_PLACE_TCL = /work/b.tcl"]
    out = GP.orpatch_post_gpl_lines(cfg, None, O2)
    assert "export OT_ORPATCH_PREV_POST_GPL = /work/o.tcl" in out
    assert out[-1] == "override export POST_GLOBAL_PLACE_TCL = /work/orpatch_post_gpl.tcl"


def test_o2_post_gpl_no_prev_hook():
    out = GP.orpatch_post_gpl_lines([], None, O2)
    assert "export OT_ORPATCH_PREV_POST_GPL = " in out


def test_o2_estimate_without_router_range_refused():
    # mutation control (COORD rule 3): an estimate on a layer range the router is not given is a false gain
    with pytest.raises(SystemExit):
        GP.orpatch_post_gpl_lines([], None, {"OT_EST_NET_LAYERS": "1"})


def test_o2_hook_and_grt_pre_clear():
    h = (HERE / "orpatch_post_gpl.tcl").read_text()
    assert "OT_ORPATCH_PREV_POST_GPL" in h and "-budget $::env(OT_GRT_NET_LAYERS_BUDGET)" in h
    assert h.index("source $::env(OT_ORPATCH_PREV_POST_GPL)") < h.index("promoted [set_net_routing_layers")
    t = (HERE / "grt_pre.tcl").read_text()
    assert t.index("set_net_routing_layers -clear") < t.index("promoted [set_net_routing_layers")


IMG5 = {"OT_KIT_ORFS_IMAGE": "openroad/orfs:asap7lock-ot5", "OT_GRT_NET_LAYERS": "100 M6-M8"}


def test_ot5_residual_knob():
    out = GP.orpatch_lines({**IMG5, "OT_GRT_NET_LAYERS_BUDGET": "0.3", "OT_GRT_NET_LAYERS_RESIDUAL": "1"})
    assert "export OT_GRT_NET_LAYERS_RESIDUAL = 1" in out
    assert "export OT_GRT_ITER_LOG = 0" in GP.orpatch_lines({"OT_KIT_ORFS_IMAGE": "openroad/orfs:asap7lock-ot5",
                                                            "OT_GRT_ITER_LOG": "0"})


@pytest.mark.parametrize("env", [
    {**IMG5, "OT_GRT_NET_LAYERS_RESIDUAL": "1"},                                              # no budget
    {"OT_KIT_ORFS_IMAGE": "openroad/orfs:asap7lock-ot5", "OT_GRT_NET_LAYERS_RESIDUAL": "1",
     "OT_GRT_NET_LAYERS_BUDGET": "0.3"},                                                      # no promotion
    {**IMG5, "OT_GRT_NET_LAYERS_BUDGET": "0.3", "OT_GRT_NET_LAYERS_RESIDUAL": "yes"},
    {"OT_KIT_ORFS_IMAGE": "openroad/orfs:asap7lock-ot5", "OT_GRT_ITER_LOG": "1"},             # only 0 is a value
])
def test_ot5_bad_values_refused(env):
    with pytest.raises(SystemExit):
        GP.orpatch_lines(env)


def test_residual_probe_route_in_hooks():
    """patch 72 hooks: probe global_route runs only under OT_GRT_NET_LAYERS_RESIDUAL=1, after the ranges are cleared and
    before the promotion, in both grt_pre.tcl and orpatch_post_gpl.tcl"""
    for name, promo in (("grt_pre.tcl", "promoted [set_net_routing_layers"),
                        ("orpatch_post_gpl.tcl", "post-GPL promoted [set_net_routing_layers")):
        t = (HERE / name).read_text()
        c = t.index("set_net_routing_layers -clear")
        r = t.index("OT_GRT_NET_LAYERS_RESIDUAL)]")
        p = t.index("global_route -allow_congestion -congestion_iterations 10")
        assert c < r < p < t.index(promo), name


def test_ot5_res_profile():
    """COORD ruling 506f8ff: OT_ORPATCH_PROFILE=ot5-res = ot5 image + residual layer budget; explicit knobs win whole; off/unset = none."""
    P = {"OT_ORPATCH_PROFILE": "ot5-res"}
    out = GP.orpatch_lines(P)
    for l in ("export OT_GRT_NET_LAYERS = 100 M6-M8", "export OT_GRT_NET_LAYERS_SOFT = 1", "export OT_GRT_NET_LAYERS_BUDGET = 0.3",
              "export OT_GRT_NET_LAYERS_RESIDUAL = 1", "export OT_EST_NET_LAYERS = 1"):
        assert l in out
    assert GP.orpatch_post_gpl_lines([], None, P)[-1] == "export POST_GLOBAL_PLACE_TCL = /work/orpatch_post_gpl.tcl"
    with tempfile.TemporaryDirectory() as d:
        assert GP.write_orfs_image(d, P) == "openroad/orfs:asap7lock-ot6"                            # ROUTER-DEFAULT-1206: the router part is default
        assert GP.write_orfs_image(d, {**P, "OT_ORPATCH_ROUTER": "stock"}) == "openroad/orfs:asap7lock-ot5"
        assert GP.write_orfs_image(d, {**P, "OT_KIT_ORFS_IMAGE": "asap7lock-ot4"}) == "openroad/orfs:asap7lock-ot4"   # explicit wins
    ex = GP.orpatch_lines({**P, "OT_KIT_ORFS_IMAGE": "asap7lock-ot4", "OT_RSZ_DNT_SKIP": "1"})
    assert ex == ["# TOOL-ORPATCH (gen env OT_RSZ_DNT_SKIP): repair skips dont_touch loads / nets instead of RSZ-3006 (O5) (patched image)",
                  "export OT_RSZ_DNT_SKIP = 1"]                         # an explicit arm is never mixed with the profile
    for off in ({"OT_ORPATCH_PROFILE": "off"}, {"OT_ORPATCH_PROFILE": "stock"}, {"OT_ORPATCH_ROUTER": "stock"}):
        assert GP.orpatch_lines(off) == [] and GP.orpatch_post_gpl_lines([], None, off) == []
    with pytest.raises(SystemExit):
        GP.orpatch_lines({"OT_ORPATCH_PROFILE": "ot9"})


def test_ot6_drt_profile_opt_in():
    """TOOL-DRT0255: OT_ORPATCH_PROFILE=ot6-drt = the ot5-res knobs on image ot6 + OT_DRT_TOP_WRONGWAY=1 in config.mk (make exports it to
    openroad); ot5-res and unset do not carry the knob."""
    P = {"OT_ORPATCH_PROFILE": "ot6-drt"}
    out = GP.orpatch_lines(P)
    assert "export OT_DRT_TOP_WRONGWAY = 1" in out
    assert out == GP.orpatch_lines({"OT_ORPATCH_PROFILE": "ot5-res"})            # ROUTER-DEFAULT-1206: every profile carries the ot6 router
    with tempfile.TemporaryDirectory() as d:
        assert GP.write_orfs_image(d, P) == "openroad/orfs:asap7lock-ot6"
    ot5 = GP.orpatch_lines({"OT_ORPATCH_PROFILE": "ot5-res", "OT_ORPATCH_ROUTER": "stock"})
    assert ot5 and not any("DRT_TOP_WRONGWAY" in l for l in ot5) and [l for l in out if "DRT_TOP_WRONGWAY" not in l] == ot5
    alone = GP.orpatch_lines({"OT_KIT_ORFS_IMAGE": "asap7lock-ot6", "OT_DRT_TOP_WRONGWAY": "1"})
    assert alone[-1] == "export OT_DRT_TOP_WRONGWAY = 1" and not any("NET_LAYERS" in l for l in alone)
    with pytest.raises(SystemExit):
        GP.orpatch_lines({"OT_DRT_TOP_WRONGWAY": "1"})                      # no image: the stock binary has no knob


def test_router_default_1206():
    """ROUTER-DEFAULT-1206 (OWNER 12-06): no profile = image ot6 + OT_DRT_TOP_WRONGWAY=1 only (no layer-budget knob); off / stock / OT_ORPATCH_ROUTER=stock
    revert byte for byte; an explicit image or knob in the gen env wins whole."""
    out = GP.orpatch_lines({})
    assert out[-1] == "export OT_DRT_TOP_WRONGWAY = 1" and not any("NET_LAYERS" in l or "OT_EST" in l for l in out)
    with tempfile.TemporaryDirectory() as d:
        assert GP.write_orfs_image(d, {}) == "openroad/orfs:asap7lock-ot6"
        assert (Path(d) / "orfs_image").read_text() == "openroad/orfs:asap7lock-ot6\n"
    for rev in ({"OT_ORPATCH_PROFILE": "stock"}, {"OT_ORPATCH_PROFILE": "off"}, {"OT_ORPATCH_ROUTER": "stock"}):
        with tempfile.TemporaryDirectory() as d2:                             # a fresh kit dir: no orfs_image file at all
            assert GP.orpatch_lines(rev) == [] and GP.write_orfs_image(d2, rev) is None and not (Path(d2) / "orfs_image").exists()
    with tempfile.TemporaryDirectory() as d:
        assert GP.write_orfs_image(d, {"OT_KIT_ORFS_IMAGE": "asap7lock-ot5"}) == "openroad/orfs:asap7lock-ot5"
    assert GP.orpatch_lines({"OT_KIT_ORFS_IMAGE": "asap7lock-ot5"}) == []          # explicit arm: no default WRONGWAY mixed in


# ---------------------------------------------------------------------------------- ROUTER-BY-BUILD 12-26 (SVC-LO-A): the router fix follows the image
WW = "export OT_DRT_TOP_WRONGWAY = 1"


@pytest.mark.parametrize("image", ["openroad/orfs:asap7lock-ot6", "asap7lock-ot6", "openroad/orfs:asap7lock-ot6-e13-0ccf995a", "openroad/orfs:asap7lock-ot6-e7ba2281",
                                   "openroad/orfs:kvlane-ba2281ec", "openroad/orfs:asap7lock-ot7-report64-1210"])
def test_a_named_image_with_the_patch_gets_the_router_fix(image):
    assert WW in GP.orpatch_lines({"OT_KIT_ORFS_IMAGE": image})
    assert WW in GP.orpatch_lines({"OT_KIT_ORFS_IMAGE": image, "OT_GRT_NET_LAYERS": "100 M6-M8"})         # with other knobs of its own
    assert WW in GP.orpatch_lines({"OT_KIT_ORFS_IMAGE": image, "OT_ORPATCH_PROFILE": "ot5-res"})
    assert "OT_DRT_TOP_WRONGWAY" not in " ".join(GP.orpatch_lines({"OT_KIT_ORFS_IMAGE": image, "OT_ORPATCH_ROUTER": "stock"}))
    assert "OT_DRT_TOP_WRONGWAY" not in " ".join(GP.orpatch_lines({"OT_KIT_ORFS_IMAGE": image, "OT_ORPATCH_PROFILE": "stock"}))
    assert GP.orpatch_env({"OT_KIT_ORFS_IMAGE": image})["OT_KIT_ORFS_IMAGE"] == image                      # the image stays the named one


@pytest.mark.parametrize("image", ["openroad/orfs:asap7lock-ot5", "openroad/orfs:asap7lock-ot1", "openroad/orfs:asap7lock", "openroad/orfs:latest", "opentallas/orfs:asap7lock-grtT3"])
def test_a_named_image_without_the_patch_does_not(image, monkeypatch):
    monkeypatch.setattr(GP.subprocess, "run", lambda *a, **k: pytest.fail("a known image needs no docker"))
    assert "OT_DRT_TOP_WRONGWAY" not in " ".join(GP.orpatch_lines({"OT_KIT_ORFS_IMAGE": image}))


@pytest.mark.parametrize("rc, label, want, warn", [(0, "6cb3f2b+80-drt-top-wrongway.patch:411f", True, False), (0, "6cb3f2b+72-x.patch:1", False, False), (1, "", False, True)])
def test_an_unknown_image_is_asked_for_its_label(rc, label, want, warn, monkeypatch, capsys):
    from types import SimpleNamespace
    monkeypatch.setattr(GP.subprocess, "run", lambda *a, **k: SimpleNamespace(returncode=rc, stdout=label + "\n", stderr=""))
    assert (WW in GP.orpatch_lines({"OT_KIT_ORFS_IMAGE": "openroad/orfs:mine"})) is want
    assert ("ROUTER WARN" in capsys.readouterr().err) is warn


def test_the_default_is_unchanged():
    assert GP.orpatch_env({}) == GP.ORPATCH_ROUTER_DEFAULT and GP.orpatch_env({"OT_ORPATCH_ROUTER": "stock"}) == {"OT_ORPATCH_ROUTER": "stock"}


def test_a_knob_set_by_hand_wins():
    env = {"OT_KIT_ORFS_IMAGE": "openroad/orfs:asap7lock-ot6", "OT_DRT_TOP_WRONGWAY": "0"}
    assert GP.orpatch_env(env)["OT_DRT_TOP_WRONGWAY"] == "0"
