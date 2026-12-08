import die_bays as B


def test_patch_chains_after_the_kits_own_hooks(tmp_path):
    (tmp_path / "config.mk").write_text("export DESIGN_NAME = x\nexport POST_PDN_TCL = /work/mine.tcl\n")
    assert B.patch(tmp_path)
    cfg = (tmp_path / "config.mk").read_text()
    assert cfg.count("export POST_PDN_TCL") == 1 and "post_pdn_bays_chain.tcl" in cfg and "POST_DETAIL_ROUTE_TCL" in cfg
    chain = (tmp_path / "post_pdn_bays_chain.tcl").read_text()
    assert chain.index("/work/mine.tcl") < chain.index("/work/die_bays.tcl")
    assert not B.patch(tmp_path)


def test_a_bay_with_metal_is_reported():
    bays = [(0, 0, 6480, 810), (69120, 0, 75600, 810)]
    shapes = [("wire", "M3", (100, 100, 200, 5000)), ("pg", "M7", (6480, 0, 6768, 810))]
    assert B.offending(bays, shapes) == {0: ("wire", "M3")}
