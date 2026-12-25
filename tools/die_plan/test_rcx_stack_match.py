"""TOOLFIX-RCX 12-24 (QC-SLW-PROOF 6c64414cf9d0): sign-off picks the RCX rules from the DATABASE's routing layers and refuses a kit that does not match
(no fallback to the 10-layer rcx_patterns.rules, which crashes OpenRCX on a 13-layer database); kitless derives the stack13 config from the same layers.
No OpenROAD: the layer list is stubbed.
    python3 -m pytest -q tools/die_plan/test_rcx_stack_match.py"""
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import kitless as KL  # noqa: E402
import signoff as SO  # noqa: E402

L10 = ["M%d" % i for i in range(1, 10)] + ["Pad"]
L13 = ["M%d" % i for i in range(1, 14)] + ["Pad"]
L14 = ["M%d" % i for i in range(1, 15)] + ["Pad"]
TEXT = "source %s/setRC.tcl\nextract_parasitics -ext_model_file %s/rcx_patterns.rules\nwrite_spef /out/rcx.spef\n" % (SO.PLAT, SO.PLAT)


def kit(tmp_path, ver=None, kit_json=True, rules=True, name="kit"):
    k = tmp_path / name
    k.mkdir()
    if ver and kit_json:
        (k / (ver + "_kit.json")).write_text("{}")
    if ver and rules:
        (k / (ver + ".rcx.rules")).write_text("rules")
        (k / "setRC_rcx.tcl").write_text("# STACK13 BEGIN\nset_layer_rc -layer M13\n# STACK13 END\n")
    return k


def test_layers_pick_the_stack():
    assert SO.rcx_stack_for_layers(L10) == "stock" and SO.rcx_stack_for_layers(L13) == "stack13" and SO.rcx_stack_for_layers(L14) == "stack14"
    for bad in ([], ["Pad"], ["M%d" % i for i in range(1, 12)]):
        with pytest.raises(SO.RcxStackMismatch):
            SO.rcx_stack_for_layers(bad)


def test_ten_layer_db_with_plain_kit_keeps_the_stock_rules(tmp_path):
    assert SO.rcx_rules_decision(L10, str(kit(tmp_path))) == "stock"
    assert SO.rcx_rules_decision(L10, None) == "stock"
    od = tmp_path / "od"
    od.mkdir()
    assert SO.stack14_session(TEXT, str(kit(tmp_path, name="k2")), od, L10) == TEXT


def test_thirteen_layer_db_with_stack13_kit_uses_its_rules(tmp_path):
    k = kit(tmp_path, "stack13")
    od = tmp_path / "od"
    od.mkdir()
    out = SO.stack14_session(TEXT, str(k), od, L13)
    assert "-ext_model_file /out/stack13.rcx.rules" in out and "rcx_patterns" not in out and "set_layer_rc -layer M13" in out
    assert (od / "stack13.rcx.rules").is_file()


def test_thirteen_layer_db_with_ten_layer_kit_is_refused_not_downgraded(tmp_path):
    od = tmp_path / "od"
    od.mkdir()
    for k in (kit(tmp_path), None):
        with pytest.raises(SO.RcxStackMismatch, match="refused"):
            SO.stack14_session(TEXT, str(k) if k else None, od, L13)


def test_thirteen_layer_db_with_kit_lacking_stack13_kit_json_is_refused(tmp_path):
    k = kit(tmp_path, "stack13", kit_json=False)
    with pytest.raises(SO.RcxStackMismatch, match="stack13_kit.json"):
        SO.rcx_rules_decision(L13, str(k))


def test_thirteen_layer_db_with_kit_lacking_the_rules_is_refused(tmp_path):
    k = kit(tmp_path, "stack13", rules=False)
    with pytest.raises(SO.RcxStackMismatch, match="stack13.rcx.rules"):
        SO.rcx_rules_decision(L13, str(k))


def test_layers_and_kit_stack_must_match(tmp_path):
    with pytest.raises(SO.RcxStackMismatch):
        SO.rcx_rules_decision(L13, str(kit(tmp_path, "stack14")))
    with pytest.raises(SO.RcxStackMismatch):
        SO.rcx_rules_decision(L10, str(kit(tmp_path, "stack13", name="k2")))


def test_spef_session_is_untouched_whatever_the_layers(tmp_path):
    spef = "read_spef /out/x.spef\n"
    assert SO.stack14_session(spef, None, tmp_path, L13) == spef


def test_kitless_stack13_config_follows_the_database_layers():
    assert KL.stack13_cfg_for_layers(L13) is True and KL.stack13_cfg_for_layers(L10) is False
    assert KL.stack13_cfg_for_layers(L13, True) is True and KL.stack13_cfg_for_layers(L10, False) is False
    for layers, flag in ((L13, False), (L10, True), (L14, None), ([], None)):
        with pytest.raises(KL.KitlessError):
            KL.stack13_cfg_for_layers(layers, flag)


def test_kit_carrying_two_stacks_is_ambiguous_and_refused(tmp_path):
    k = kit(tmp_path, "stack13")
    (k / "stack14_kit.json").write_text("{}")
    with pytest.raises(SO.RcxStackMismatch, match="do not match"):
        SO.rcx_rules_decision(L13, str(k))


# ---- review PR-REVIEW-2 (419376d1e): limits, rules-only kit, the probe itself, kitless.main ----------------------------------------------------

def test_layer_limits_m9_stock_m10_m12_m15_refused():
    top = lambda n: ["M%d" % i for i in range(1, n + 1)]
    assert SO.rcx_stack_for_layers(top(9)) == "stock" and SO.rcx_stack_for_layers(top(8)) == "stock"
    assert SO.rcx_stack_for_layers(top(13)) == "stack13" and SO.rcx_stack_for_layers(top(14)) == "stack14"
    for n in (10, 11, 12, 15):
        with pytest.raises(SO.RcxStackMismatch, match=f"M{n}"):
            SO.rcx_stack_for_layers(top(n))


def test_kit_with_only_the_rules_file_is_a_stack_kit(tmp_path):
    """the `have` test looks at the kit json AND the rules file: a stack13.rcx.rules alone under a 10-layer database is refused, and a stack13
    database with rules but no kit json is refused (the json is also checked)."""
    k = tmp_path / "k"
    k.mkdir()
    (k / "stack13.rcx.rules").write_text("r")
    with pytest.raises(SO.RcxStackMismatch, match="do not match"):
        SO.rcx_rules_decision(L10, str(k))
    k2 = tmp_path / "k2"
    k2.mkdir()
    (k2 / "stack13_kit.json").write_text("{}")
    with pytest.raises(SO.RcxStackMismatch, match="do not match"):
        SO.rcx_rules_decision(L10, str(k2))


FAKE_DOCKER = """#!/bin/bash
# fake docker: logs its argv; for the layer probe prints OT_RCX_LAYER lines read from $FAKE_LAYERS
echo "$@" >> "$FAKE_LOG"
for a in "$@"; do
  case "$a" in *:/out) out="${a%%:/out}";; esac
done
if [ -f "$out/rcx_layers.tcl" ]; then
  cp "$out/rcx_layers.tcl" "$FAKE_LOG.tcl"
  cat "$FAKE_LAYERS" 2>/dev/null
fi
exit 0
"""


def fake_docker(tmp_path, monkeypatch, layers):
    d = tmp_path / "docker"
    d.write_text(FAKE_DOCKER)
    d.chmod(0o755)
    lay = tmp_path / "layers.txt"
    lay.write_text("".join("OT_RCX_LAYER %s\n" % n for n in layers))
    monkeypatch.setenv("FAKE_LOG", str(tmp_path / "docker.log"))
    monkeypatch.setenv("FAKE_LAYERS", str(lay))
    return str(d)


def test_db_routing_layers_runs_the_probe_read_only_on_the_named_odb(tmp_path, monkeypatch):
    dk = fake_docker(tmp_path, monkeypatch, L13)
    base, od = tmp_path / "base", tmp_path / "od"
    base.mkdir(); od.mkdir()
    assert SO.db_routing_layers(base, "my_6_final.odb", od, "img:1", dk) == ["M%d" % i for i in range(1, 14)] + ["Pad"]
    assert "read_db /base/my_6_final.odb\n" in (tmp_path / "docker.log.tcl").read_text()
    argv = (tmp_path / "docker.log").read_text()
    assert f"{base}:/base:ro" in argv and "--network none" in argv and "img:1" in argv and "/out/rcx_layers.tcl" in argv
    assert 'getType] == "ROUTING"' in SO.PROBE_LAYERS_TCL and "OT_RCX_LAYER" in SO.PROBE_LAYERS_TCL


def test_db_routing_layers_refuses_empty_output_and_ignores_unanchored_lines(tmp_path, monkeypatch):
    base, od = tmp_path / "base", tmp_path / "od"
    base.mkdir(); od.mkdir()
    dk = fake_docker(tmp_path, monkeypatch, [])
    with pytest.raises(SO.RcxStackMismatch, match="could not read the routing layers"):
        SO.db_routing_layers(base, "6_final.odb", od, "img", dk)
    (tmp_path / "layers.txt").write_text("noise OT_RCX_LAYER M1\nOT_RCX_LAYER M2 extra\nOT_RCX_LAYER M3\n")
    assert SO.db_routing_layers(base, "6_final.odb", od, "img", dk) == ["M3"]


def corner_inputs(tmp_path, monkeypatch, layers, kit_dir=None):
    dk = fake_docker(tmp_path, monkeypatch, layers)
    k = tmp_path / "kit"
    k.mkdir(exist_ok=True)
    (k / "config.mk").write_text("export TC_LIB_FILES = $(TC_NLDM_LIB_FILES)\n")
    base = tmp_path / "base"
    base.mkdir(exist_ok=True)
    (tmp_path / "c.sdc").write_text("# sdc\n")
    disc = dict(kit=str(kit_dir or k), base=str(base), sdc=str(tmp_path / "c.sdc"), spef=None, odb="my_6_final.odb")
    return dk, disc


def test_run_corner_probes_the_database_unless_dry(tmp_path, monkeypatch):
    dk, disc = corner_inputs(tmp_path, monkeypatch, L13)
    log = tmp_path / "docker.log"
    r = SO.run_corner("tt", disc, tmp_path / "o1", docker=dk, dry=True)
    assert "cmd" in r and not log.exists(), "dry=True must never call docker (no probe)"
    # real run: the probe runs first with the db's name, and the 13-layer database meets a 10-layer kit -> refused before the session container starts
    with pytest.raises(SO.RcxStackMismatch, match="stack13"):
        SO.run_corner("tt", disc, tmp_path / "o2", docker=dk, dry=False)
    assert "read_db /base/my_6_final.odb" in (tmp_path / "docker.log.tcl").read_text()
    assert len(log.read_text().splitlines()) == 1, "only the probe ran, not the session"


def test_run_corner_with_matching_stack13_kit_writes_the_stack13_session(tmp_path, monkeypatch):
    k = kit(tmp_path, "stack13", name="kit13")
    (k / "config.mk").write_text("export TC_LIB_FILES = $(TC_NLDM_LIB_FILES)\n")
    dk, disc = corner_inputs(tmp_path, monkeypatch, L13, k)
    monkeypatch.setattr(SO.subprocess, "call", lambda *a, **kw: 0)
    monkeypatch.setattr(SO, "corner_result", lambda *a, **kw: {})
    monkeypatch.setattr(SO, "consumed_clock_model_coverage", lambda *a, **kw: None)
    SO.run_corner("tt", disc, tmp_path / "o3", docker=dk, dry=False)
    sess = (tmp_path / "o3" / "tt" / "session.tcl").read_text()
    assert "-ext_model_file /out/stack13.rcx.rules" in sess and "rcx_patterns.rules" not in sess
    assert (tmp_path / "o3" / "tt" / "stack13.rcx.rules").is_file()


def run_main(tmp_path, monkeypatch, layers, extra=()):
    built = {}
    monkeypatch.setattr(SO, "db_routing_layers", lambda base, name, od, *a, **kw: layers)
    monkeypatch.setattr(KL, "build_kit", lambda *a, **kw: built.update(kw) or {"ok": 1})
    rc = KL.main(["--unit", "u", "--odb", str(tmp_path / "6_final.odb"), "--sha", "0" * 64, "--out", str(tmp_path / "out"), *extra])
    return rc, built


def test_kitless_main_derives_stack13_from_the_database(tmp_path, monkeypatch, capsys):
    rc, built = run_main(tmp_path, monkeypatch, L13)
    assert rc == 0 and built["stack13_cfg"] is True
    rc, built = run_main(tmp_path, monkeypatch, L10)
    assert rc == 0 and built["stack13_cfg"] is False
    rc, built = run_main(tmp_path, monkeypatch, L10, ["--no-sdc"])
    assert rc == 0 and built["stack13_cfg"] is False, "--no-sdc no longer forces stack13 on a 10-layer database"
    rc, built = run_main(tmp_path, monkeypatch, L13, ["--stack13-config"])
    assert rc == 0 and built["stack13_cfg"] is True


def test_kitless_main_refuses_a_contradicting_flag_with_exit_3(tmp_path, monkeypatch, capsys):
    for layers, flag in ((L13, "--no-stack13-config"), (L10, "--stack13-config"), (L14, "--stack13-config")):
        rc, built = run_main(tmp_path, monkeypatch, layers, [flag])
        assert rc == 3 and not built
    assert "KITLESS FAILED-INPUT" in capsys.readouterr().err
