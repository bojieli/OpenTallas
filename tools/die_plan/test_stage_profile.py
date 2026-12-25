import io
import stage_profile as SP


def test_default_is_stage1_and_env_and_kit(tmp_path):
    assert SP.stage({}) == 1 and SP.is_stage1({})
    assert SP.stage({"OT_STAGE": "2"}) == 2 and SP.stage({"OT_STAGE": "junk"}) == 1
    assert SP.write_kit_marker(tmp_path, {"OT_STAGE": "2"}) == 2
    assert SP.stage({}, kit=tmp_path) == 2
    assert SP.stage({"OT_STAGE": "1"}, kit=tmp_path) == 1          # env wins over the kit file


def test_advisory_prints_one_line_and_never_fails(tmp_path):
    out = io.StringIO()
    log = tmp_path / "adv.log"
    assert SP.advisory("SRC_MANIFEST", "tree x\n hash differs", {}, out=out, log=log) is True
    text = out.getvalue()
    assert text.count("\n") == 1 and text.startswith("STAGE1-ADVISORY SRC_MANIFEST: tree x hash differs (")
    assert log.read_text() == text
    assert SP.rc("KEYCLASH", 7, "k", {}, out=io.StringIO()) == 0
    assert SP.rc("KEYCLASH", 0, "k", {}, out=io.StringIO()) == 0


def test_stage2_strict_and_unknown_keep_the_gate():
    out = io.StringIO()
    assert SP.advisory("SRC_MANIFEST", "x", {"OT_STAGE": "2"}, out=out) is False
    assert SP.advisory("SRC_MANIFEST", "x", {"OT_STAGE1_STRICT": "1"}, out=out) is False
    assert SP.advisory("SRC_MANIFEST", "x", {"OT_STAGE1_STRICT": "keyclash,src_manifest"}, out=out) is False
    assert SP.advisory("ENV-PROVENANCE", "x", {"OT_STAGE1_STRICT": "KEYCLASH"}, out=io.StringIO()) is True
    assert SP.advisory("NETLIST_MISSING", "x", {}, out=out) is False       # not registered = blocking
    assert SP.rc("NETLIST_MISSING", 5, "x", {}) == 5
    assert out.getvalue() == ""


def test_later_stage_inputs_only():
    for p in ("child/lec/lec.json", "k/signoff/signoff.json", "a/lec.json", "x/6_final.spef", "k/PROVENANCE.json", "k/lec_post/lec.json"):
        assert SP.later_stage_input(p), p
    for p in ("child/6_final.odb", "child/x.lef", "k/netlist.v", "k/config.mk", "x/a_tt.lib", "k/constraint.sdc"):
        assert not SP.later_stage_input(p), p


def test_cli(capsys, tmp_path):
    assert SP.main(["stage"]) == 0
    assert SP.main(["advisory", "LEC", "-", "child", "lec"]) in (0, 1)
    assert SP.main(["classes"]) == 0 and "SRC_MANIFEST" in capsys.readouterr().out
