import signoff as SO


def _kit(tmp_path, design, top="M8"):
    (tmp_path / "config.mk").write_text("export DESIGN_NAME = %s\nexport MAX_ROUTING_LAYER = %s\n" % (design, top))
    return tmp_path


def test_head_block_may_use_m9_by_policy_others_may_not(tmp_path):
    scan = {"wire_layers": {"M2": 5, "M8": 3, "M9": 6}}
    head = SO.route_layer_check(_kit(tmp_path / "a", "hd_lep0N_w") if (tmp_path / "a").mkdir() is None else None, scan)
    assert head["verdict"] == "PASS" and head["basis"] == "HEAD policy M9"
    (tmp_path / "b").mkdir()
    qc = SO.route_layer_check(_kit(tmp_path / "b", "cbn_q00"), scan)
    assert qc["verdict"] == "FAIL" and "basis" not in qc


def test_head_policy_does_not_allow_above_m9(tmp_path):
    (tmp_path / "c").mkdir()
    r = SO.route_layer_check(_kit(tmp_path / "c", "hd_spn"), {"wire_layers": {"M9": 1, "M10": 2}})
    assert r["verdict"] == "FAIL" and "M10" in r["reason"]
