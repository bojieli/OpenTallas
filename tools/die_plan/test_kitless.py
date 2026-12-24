import hashlib
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kitless as KL  # noqa: E402
import hold_eco_internal_run as HR  # noqa: E402

UNIT = "sle_su_x__cl0"


def world(tmp_path, sdc=True, libs=True):
    odb = tmp_path / "src" / "6_final.odb"
    odb.parent.mkdir()
    odb.write_bytes(b"odb-bytes")
    sha = hashlib.sha256(b"odb-bytes").hexdigest()
    ex = tmp_path / "exp" / "qwen_compute" / ("%s__ax_%s" % (UNIT, sha[:10]))
    ex.mkdir(parents=True)
    rec = {"name": "dp_" + UNIT, "policy": {"insertion_bound": {"tt": 250.0, "ff": 202.5, "tol": 40.0}, "period_ps": 833.0,
                                           "uncertainty_setup_ps": 0.0, "uncertainty_hold_ps": 25.0},
           "checks": {"drc": {"count": 0}},
           "corners": {"tt": {"macro_libs": ["/old/kit/macros/ch_l0_tt.lib"], "clock_ports": ["clk"], "inputs": ["a"], "outputs": ["b"]},
                       "ff": {"macro_libs": ["/old/kit/macros/ch_l0_ff.lib"]}}}
    (ex / "signoff.json").write_text(json.dumps(rec))
    (ex / "face_guard.json").write_text("{}")
    don = tmp_path / "donor" / "k"
    don.mkdir(parents=True)
    if sdc:
        (don / "constraint.sdc").write_text("create_clock -name clk -period 833\n")
    mac = tmp_path / "bundle" / "ch_l0"
    mac.mkdir(parents=True)
    if libs:
        for n in ("ch_l0_tt.lib", "ch_l0_ff.lib", "ch_l0.lef"):
            (mac / n).write_text(n)
    return odb, sha, tmp_path / "exp", don, tmp_path / "bundle"


def test_build_kit_copies_golden_sdc_and_binds_libs(tmp_path):
    odb, sha, exp, don, mac = world(tmp_path)
    r = KL.build_kit(UNIT, odb, sha, tmp_path / "kit", [exp / "qwen_compute"], [don.parent], [mac])
    k = Path(r["kit"])
    assert (k / "constraint.sdc").read_bytes() == (don / "constraint.sdc").read_bytes()      # byte for byte, never stripped
    assert (k / "base" / "6_final.odb").read_bytes() == b"odb-bytes"
    cfg = (k / "config.mk").read_text()
    assert "DESIGN_NAME = dp_" + UNIT in cfg and "/work/macros/ch_l0_tt.lib" in cfg and "/work/macros/ch_l0_ff.lib" in cfg
    lint = json.loads((k / "sdc_lint.json").read_text())
    assert lint["insertion_ps"] == 250.0 and lint["insertion_ff_ps"] == 202.5 and lint["clock_ports"] == ["clk"]
    assert json.loads((k / "record.json").read_text())["drc"] == 0
    assert (k / "face_guard.json").is_file() and (k / "macros" / "ch_l0.lef").is_file()
    assert HR.signoff_cmd(Path("/rt"), k / "base", k, "n", tmp_path / "so", "img").count("--record") == 1


def test_no_golden_sdc_fails_closed(tmp_path):
    odb, sha, exp, don, mac = world(tmp_path, sdc=False)
    with pytest.raises(KL.KitlessError, match="golden constraint.sdc"):
        KL.build_kit(UNIT, odb, sha, tmp_path / "kit", [exp / "qwen_compute"], [don.parent], [mac])


def test_wrong_sha_and_missing_libs(tmp_path):
    odb, sha, exp, don, mac = world(tmp_path, libs=False)
    with pytest.raises(KL.KitlessError, match="is not the requested"):
        KL.build_kit(UNIT, odb, "0" * 64, tmp_path / "k1", [exp / "qwen_compute"], [don.parent], [mac])
    with pytest.raises(KL.KitlessError, match="macro libraries not found"):
        KL.build_kit(UNIT, odb, sha, tmp_path / "k2", [exp / "qwen_compute"], [don.parent], [mac])


def test_donor_sdc_lint_wins_and_plain_kit_cmd_has_no_record(tmp_path):
    odb, sha, exp, don, mac = world(tmp_path)
    (don / "sdc_lint.json").write_text('{"period_ps": 833.0, "marker": 1}')
    r = KL.build_kit(UNIT, odb, sha, tmp_path / "kit", [exp / "qwen_compute"], [don.parent], [mac])
    assert json.loads((Path(r["kit"]) / "sdc_lint.json").read_text())["marker"] == 1
    plain = tmp_path / "plain"
    plain.mkdir()
    assert "--record" not in HR.signoff_cmd(Path("/rt"), plain / "b", plain, "n", tmp_path / "so", "img")


def test_positive_out_min_record_kit_is_built_with_the_applied_value_and_a_donor_lint_still_wins(tmp_path):
    """OUTMIN 12-23 (COORD): a positive applied out_min no longer refuses: the kit's sdc_lint.json carries hold_out_min_applied_ps; a donor sdc_lint.json
    (the original kit's own context) is still taken as before"""
    odb, sha, exp, don, mac = world(tmp_path)
    sj = exp / "qwen_compute" / ("%s__ax_%s" % (UNIT, sha[:10])) / "signoff.json"
    rec = json.loads(sj.read_text())
    for c in ("tt", "ff"):
        rec["corners"][c]["overlay"] = "applied vclk in_min -85 out_min 196.6"
    sj.write_text(json.dumps(rec))
    r0 = KL.build_kit(UNIT, odb, sha, tmp_path / "k0", [exp / "qwen_compute"], [don.parent], [mac])
    l0 = json.loads((Path(r0["kit"]) / "sdc_lint.json").read_text())
    assert l0["hold_out_min_applied_ps"] == 196.6 and l0["seam_hold_ps"] == 85.0
    (don / "sdc_lint.json").write_text('{"period_ps": 833.0, "hold_in_min_ps": -85.0, "hold_out_min_ps": -25.0, "tap_window_ps": 221.6, "marker": 2}')
    r = KL.build_kit(UNIT, odb, sha, tmp_path / "k1", [exp / "qwen_compute"], [don.parent], [mac])
    assert json.loads((Path(r["kit"]) / "sdc_lint.json").read_text())["marker"] == 2


def test_marked_overlay_without_donor_needs_plan(tmp_path):
    odb, sha, exp, don, mac = world(tmp_path)
    (don / "constraint.sdc").write_text("create_clock -name clk -period 833\n# OT_CORE_TAP_CORNER_FILE core_taps_ff.sdc\n")
    with pytest.raises(KL.KitlessError, match="no --plan"):
        KL.build_kit(UNIT, odb, sha, tmp_path / "kit", [exp / "qwen_compute"], [don.parent], [mac])
    (don / "core_taps_ff.sdc").write_text("# overlay\n")
    r = KL.build_kit(UNIT, odb, sha, tmp_path / "kit2", [exp / "qwen_compute"], [don.parent], [mac])
    assert (Path(r["kit"]) / "core_taps_ff.sdc").read_text() == "# overlay\n"


def test_missing_overlay_allowed_is_labelled_and_stage1_record_falls_back(tmp_path):
    odb, sha, exp, don, mac = world(tmp_path)
    (don / "constraint.sdc").write_text("create_clock -name clk -period 833\n# OT_CORE_TAP_CORNER_FILE core_taps_ff.sdc\n")
    exact = exp / "qwen_compute" / ("%s__ax_%s" % (UNIT, sha[:10]))
    full = json.loads((exact / "signoff.json").read_text())
    (exact / "signoff.json").write_text(json.dumps({"stage1": True}))          # stage-1 record, no corners
    other = exp / "qwen_compute" / (UNIT + "__ax_1111111111")
    other.mkdir()
    (other / "signoff.json").write_text(json.dumps(full))
    r = KL.build_kit(UNIT, odb, sha, tmp_path / "kit", [exp / "qwen_compute"], [don.parent], [mac], allow_missing_overlay=True)
    assert "ABSENT" in r["sources"]["core_taps_ff.sdc"]
    assert "diagnostic" in (Path(r["kit"]) / "core_taps_ff.sdc").read_text()


def test_notes_for_missing_overlay_and_borrowed_record(tmp_path):
    odb, sha, exp, don, mac = world(tmp_path)
    (don / "constraint.sdc").write_text("create_clock -name clk -period 833\n# OT_CORE_TAP_CORNER_FILE core_taps_ff.sdc\n")
    exact = exp / "qwen_compute" / ("%s__ax_%s" % (UNIT, sha[:10]))
    full = json.loads((exact / "signoff.json").read_text())
    (exact / "signoff.json").write_text(json.dumps({"stage1": True}))
    other = exp / "qwen_compute" / (UNIT + "__ax_2222222222")
    other.mkdir()
    (other / "signoff.json").write_text(json.dumps(full))
    r = KL.build_kit(UNIT, odb, sha, tmp_path / "kit", [exp / "qwen_compute"], [don.parent], [mac], allow_missing_overlay=True)
    k = Path(r["kit"])
    assert "FF HOLD UNVERIFIED" in (k / "RECORD_NOTE.txt").read_text() and r["ff_hold_unverified"]
    b = json.loads((k / "BORROWED.json").read_text())
    assert b["borrowed_from_sha_dir"].endswith("2222222222") and b["timed_odb_sha256"] == sha


def test_capsule_supplies_sdc_and_overlay(tmp_path):
    import tarfile
    odb, sha, exp, don, mac = world(tmp_path, sdc=False)
    exact = exp / "qwen_compute" / ("%s__ax_%s" % (UNIT, sha[:10]))
    (tmp_path / "c").mkdir()
    (tmp_path / "c" / "constraint.sdc").write_text("create_clock -name clk -period 833\\n# OT_CORE_TAP_CORNER_FILE core_taps_ff.sdc\\n")
    (tmp_path / "c" / "core_taps_ff.sdc").write_text("# real overlay\\n")
    with tarfile.open(exact / "stage2_kit.tar.gz", "w:gz") as t:
        t.add(tmp_path / "c" / "constraint.sdc", arcname="constraint.sdc")
        t.add(tmp_path / "c" / "core_taps_ff.sdc", arcname="core_taps_ff.sdc")
    r = KL.build_kit(UNIT, odb, sha, tmp_path / "kit", [exp / "qwen_compute"], [], [mac])
    assert (Path(r["kit"]) / "core_taps_ff.sdc").read_text() == "# real overlay\\n"
    assert "ABSENT" not in str(r["sources"].get("core_taps_ff.sdc"))


def test_spef_binding(tmp_path):
    odb, sha, exp, don, mac = world(tmp_path)
    sp = tmp_path / "x.spef"
    sp.write_text('*SPEF "IEEE 1481-1998"\\n*DESIGN "dp_%s"\\n' % UNIT)
    man = tmp_path / "MANIFEST.json"
    man.write_text(json.dumps({"odb_sha256": sha, "files": {"6_final.spef": hashlib.sha256(sp.read_bytes()).hexdigest()}}))
    r = KL.build_kit(UNIT, odb, sha, tmp_path / "kit", [exp / "qwen_compute"], [don.parent], [mac], spef=sp, spef_manifest=man)
    assert json.loads((Path(r["kit"]) / "SPEF.json").read_text())["odb_is_the_units_own"]
    man.write_text(json.dumps({"odb_sha256": "0" * 64, "files": {}}))
    with pytest.raises(KL.KitlessError, match="keyed by odb"):
        KL.build_kit(UNIT, odb, sha, tmp_path / "kit2", [exp / "qwen_compute"], [don.parent], [mac], spef=sp, spef_manifest=man)


def test_no_sdc_kit_has_config_libs_and_base_but_no_timing_claim(tmp_path):
    odb, sha, exp, don, mac = world(tmp_path, sdc=False)
    out = tmp_path / "kit"
    r = KL.build_kit(UNIT, odb, sha, out, [exp], [don], [mac], no_sdc=True)
    assert not (out / "constraint.sdc").exists() and not (out / "sdc_lint.json").exists() and not (out / "core_taps_ff.sdc").exists()
    assert (out / "config.mk").is_file() and "PLATFORM = asap7" in (out / "config.mk").read_text() and (out / "base" / "6_final.odb").is_file()
    assert (out / "macros" / "ch_l0_tt.lib").is_file() and (out / "record.json").is_file()
    assert r["no_sdc"] is True and r["timing"].startswith("NOT MEASURED") and json.loads((out / "NO_SDC.json").read_text())["timing"].startswith("NOT MEASURED")
    assert json.loads((out / "KITLESS.json").read_text())["no_sdc"] is True


def test_no_sdc_kit_is_refused_by_the_timing_signoff_command(tmp_path):
    odb, sha, exp, don, mac = world(tmp_path, sdc=False)
    out = tmp_path / "kit"
    KL.build_kit(UNIT, odb, sha, out, [exp], [don], [mac], no_sdc=True)
    with pytest.raises(SystemExit, match="no constraint.sdc"):
        HR.signoff_cmd(tmp_path, out / "base", out, "n", tmp_path / "o", "img")


def test_default_still_refuses_a_missing_sdc(tmp_path):
    odb, sha, exp, don, mac = world(tmp_path, sdc=False)
    with pytest.raises(KL.KitlessError, match="no golden constraint.sdc"):
        KL.build_kit(UNIT, odb, sha, tmp_path / "kit", [exp], [don], [mac])


def test_eco_reroute_kit_parse_needs_no_sdc(tmp_path):
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "physloop" / "actions"))
    import eco_reroute as E
    odb, sha, exp, don, mac = world(tmp_path, sdc=False)
    out = tmp_path / "kit"
    KL.build_kit(UNIT, odb, sha, out, [exp], [don], [mac], no_sdc=True)
    db, rpt, sdc = E.kit_files(out)
    assert sdc == ""                       # no kit SDC: eco_reroute then reads timing as not measured


def test_no_sdc_kit_records_missing_macro_libs_instead_of_failing(tmp_path):
    odb, sha, exp, don, mac = world(tmp_path, sdc=True, libs=False)
    with pytest.raises(KL.KitlessError, match="macro libraries not found"):
        KL.build_kit(UNIT, odb, sha, tmp_path / "k1", [exp], [don], [mac])           # default: still fatal
    r = KL.build_kit(UNIT, odb, sha, tmp_path / "k2", [exp], [don], [mac], no_sdc=True)
    assert r["sources"]["missing_macro_libs"] == ["ch_l0_ff.lib", "ch_l0_tt.lib"] and (tmp_path / "k2" / "config.mk").is_file()


def test_no_sdc_kit_carries_the_13_layer_routing_environment(tmp_path):
    odb, sha, exp, don, mac = world(tmp_path, sdc=False)
    out = tmp_path / "kit"
    KL.build_kit(UNIT, odb, sha, out, [exp], [don], [mac], no_sdc=True)
    import re
    cfg = (out / "config.mk").read_text()
    assert re.findall(r"(?m)^export MAX_ROUTING_LAYER = (\S+)$", cfg) == ["M9"] and re.findall(r"(?m)^export MIN_ROUTING_LAYER = (\S+)$", cfg) == ["M2"]
    assert "export OT_DRT_TOP_WRONGWAY = 1" in cfg and "export SET_RC_TCL = /work/setRC_rcx.tcl" in cfg and "override export RCX_RULES = /work/stack13.rcx.rules" in cfg
    assert (out / "stack13.rcx.rules").is_file() and (out / "stack13.lef").is_file()
    rc = (out / "setRC_rcx.tcl").read_text()
    assert "STACK13 BEGIN" in rc and "set_layer_rc -layer M10" in rc


def test_default_kitless_config_is_unchanged_without_the_flag(tmp_path):
    odb, sha, exp, don, mac = world(tmp_path)
    out = tmp_path / "kit"
    KL.build_kit(UNIT, odb, sha, out, [exp], [don], [mac])
    assert "MAX_ROUTING_LAYER" not in (out / "config.mk").read_text() and not (out / "setRC_rcx.tcl").exists()
    out2 = tmp_path / "kit2"
    KL.build_kit(UNIT, odb, sha, out2, [exp], [don], [mac], stack13_cfg=True)
    assert "export MAX_ROUTING_LAYER = M9" in (out2 / "config.mk").read_text()


def test_postroute_sdc_fallback_needs_the_flag_and_is_labelled(tmp_path):
    """QC-KEEPOUT 12-11: no constraint.sdc donor survives, but the exact-sha export dir has 6_final.sdc (a real post-route SDC) -- only
    --allow-postroute-sdc (postroute_sdc=True) uses it, labelled, never silently; the default stays fail-closed."""
    odb, sha, exp, don, mac = world(tmp_path, sdc=False)
    ex = exp / "qwen_compute" / ("%s__ax_%s" % (UNIT, sha[:10]))
    (ex / "6_final.sdc").write_text("create_clock -name clk -period 833\n")
    with pytest.raises(KL.KitlessError, match="golden constraint.sdc"):
        KL.build_kit(UNIT, odb, sha, tmp_path / "kit_off", [exp / "qwen_compute"], [don.parent], [mac])
    r = KL.build_kit(UNIT, odb, sha, tmp_path / "kit_on", [exp / "qwen_compute"], [don.parent], [mac], postroute_sdc=True)
    k = Path(r["kit"])
    assert (k / "constraint.sdc").read_bytes() == (ex / "6_final.sdc").read_bytes()
    assert "POST-ROUTE SDC" in r["sources"]["constraint.sdc"]
    note = json.loads((k / "POSTROUTE_SDC.json").read_text())
    assert "6_final.sdc" in note["constraint.sdc"] and "routing-only" in note["warning"]


def test_sdc_of_another_sha_is_never_a_donor_fail_closed(tmp_path):
    """QC-MINKIT 12-11 (slw_fe_v2__cle312294d picked an SDC from another sha's dir): a decoy export dir <unit>__ax_<other> and a capsule of it
    carry a constraint.sdc; the exact-sha dir has none -> KitlessError, never the decoy.  The same SDC in the exact-sha dir is used."""
    odb, sha, exp, don, mac = world(tmp_path, sdc=False)
    root = exp / "qwen_compute"
    decoy = root / ("%s__ax_%s" % (UNIT, "f" * 10))
    decoy.mkdir()
    (decoy / "signoff.json").write_text((root / ("%s__ax_%s" % (UNIT, sha[:10])) / "signoff.json").read_text())
    (decoy / "constraint.sdc").write_text("create_clock -name clk -period 999\n")
    with pytest.raises(KL.KitlessError, match="golden constraint.sdc"):
        KL.build_kit(UNIT, odb, sha, tmp_path / "kit_decoy", [root], [don.parent], [mac])
    with pytest.raises(KL.KitlessError, match="golden constraint.sdc"):          # the decoy sits under an explicit donor root too
        KL.build_kit(UNIT, odb, sha, tmp_path / "kit_decoy2", [root], [root], [mac])
    (root / ("%s__ax_%s" % (UNIT, sha[:10])) / "constraint.sdc").write_text("create_clock -name clk -period 833\n")
    r = KL.build_kit(UNIT, odb, sha, tmp_path / "kit_ok", [root], [don.parent], [mac])
    assert "period 833" in (Path(r["kit"]) / "constraint.sdc").read_text()


def test_postroute_fallback_also_ignores_other_sha_dirs(tmp_path):
    odb, sha, exp, don, mac = world(tmp_path, sdc=False)
    root = exp / "qwen_compute"
    decoy = root / ("%s__ax_%s" % (UNIT, "e" * 10))
    decoy.mkdir()
    (decoy / "signoff.json").write_text("{}")
    (decoy / "6_final.sdc").write_text("create_clock -name clk -period 999\n")
    with pytest.raises(KL.KitlessError, match="golden constraint.sdc"):
        KL.build_kit(UNIT, odb, sha, tmp_path / "kit_p", [root], [don.parent], [mac], postroute_sdc=True)


def test_sha_dir_ok():
    assert KL.sha_dir_ok("/x/y/u__ax_abcdef0123/z", "abcdef0123" + "0" * 54)
    assert not KL.sha_dir_ok("/x/y/u__ax_ffffffffff/z", "abcdef0123" + "0" * 54)
    assert KL.sha_dir_ok("/x/donor/kit", "abcdef0123" + "0" * 54)


def _donor_with_reservation(tmp_path, name="rsv"):
    """a donor dir holding the pdn.tcl STACK13 block (stack13.keepout_tcl, as a signed kit has it), stack13_kit.json and plan_pins.json"""
    import stack13 as S13
    d = tmp_path / name
    d.mkdir()
    taps = [(10.0, 20.0), (30.0, 40.0)]
    pdn = "add_pdn_stripe -layer {M7} -width {0.288} -spacing {0.072} -pitch {5.76} -offset {1.44}\n" + S13.keepout_tcl((0.288, 0.072, 5.76, 1.44), taps, "M9")
    (d / "pdn.tcl").write_text(pdn)
    (d / "stack13_kit.json").write_text(json.dumps({"taps": [list(t) for t in taps]}))
    (d / "plan_pins.json").write_text(json.dumps({"pins": []}))
    return d


def test_kitless_m9_kit_carries_the_die_reservation_of_its_donor_and_passes_the_check(tmp_path):
    """COORD 12-11: a kitless kit routing M9 (stack13 config) takes pdn.tcl + stack13_kit.json + plan_pins.json from a donor dir that has them, so
    signoff's m9_reservation check passes on that content; the files are the donor's own bytes"""
    import signoff as SO
    odb, sha, exp, don, mac = world(tmp_path)
    rsv = _donor_with_reservation(tmp_path)
    r = KL.build_kit(UNIT, odb, sha, tmp_path / "kit", [exp / "qwen_compute"], [don.parent, rsv], [mac], stack13_cfg=True)
    k = Path(r["kit"])
    for f in KL.RESERVATION_FILES:
        assert (k / f).read_bytes() == (rsv / f).read_bytes()
    assert r["sources"]["m9_reservation"].startswith("copied")
    chk = SO.m9_reservation_check(k)
    assert chk["verdict"] == "PASS" and chk["max_routing_layer"] == "M9" and chk["tap_pads"] == 2, chk


def test_kitless_m9_kit_without_a_reservation_donor_or_without_stack13_config_still_fails(tmp_path):
    import signoff as SO
    odb, sha, exp, don, mac = world(tmp_path)
    r = KL.build_kit(UNIT, odb, sha, tmp_path / "kit_nodonor", [exp / "qwen_compute"], [don.parent], [mac], stack13_cfg=True)
    assert r["sources"]["m9_reservation"].startswith("ABSENT") and not (Path(r["kit"]) / "pdn.tcl").exists()
    assert SO.m9_reservation_check(r["kit"])["verdict"] == "FAIL"                      # nothing is derived: the check keeps failing it
    (tmp_path / "w2").mkdir()
    odb2, sha2, exp2, don2, mac2 = world(tmp_path / "w2")
    rsv = _donor_with_reservation(tmp_path, "rsv2")
    r2 = KL.build_kit(UNIT, odb2, sha2, tmp_path / "kit_nocfg", [exp2 / "qwen_compute"], [don2.parent, rsv], [mac2], stack13_cfg=False)
    assert "m9_reservation" not in r2["sources"] and not (Path(r2["kit"]) / "pdn.tcl").exists()


def test_reservation_of_another_sha_export_dir_is_never_copied(tmp_path):
    odb, sha, exp, don, mac = world(tmp_path)
    decoy = _donor_with_reservation(exp / "qwen_compute", "%s__ax_%s" % (UNIT, "f" * 10))
    (decoy / "signoff.json").write_text("{}")
    r = KL.build_kit(UNIT, odb, sha, tmp_path / "kit", [exp / "qwen_compute"], [don.parent], [mac], stack13_cfg=True)
    assert r["sources"]["m9_reservation"].startswith("ABSENT") and not (Path(r["kit"]) / "pdn.tcl").exists()


@pytest.mark.parametrize("tag, expected", [("R", []), ("L", ["LVT"]), ("SL", ["LVT", "SLVT"])])
def test_kitless_routed_thresholds(tmp_path, monkeypatch, tag, expected):
    monkeypatch.setenv("OT_NOMCAP", "1")
    monkeypatch.setenv("OT_MULTIVT", "off")
    odb, old, exp, don, mac = world(tmp_path)
    odb.write_bytes(b"\0BUF_ASAP7_75t_R\0INVx1_ASAP7_75t_" + tag.encode() + b"\0")
    sha = hashlib.sha256(odb.read_bytes()).hexdigest()
    tags = set()
    assert KL.sha256_file(odb, block=3, vt_tags=tags) == sha
    assert list(KL.timing_vts(tags)) == expected
    d = next((exp / "qwen_compute").iterdir())
    d.rename(d.with_name(d.name.replace(old[:10], sha[:10])))
    k = tmp_path / "kit"
    r = KL.build_kit(UNIT, odb, sha, k, [exp / "qwen_compute"], [don], [mac])
    assert r["sources"]["timing_vts"] == ["RVT"] + expected
    cfg = (k / "config.mk").read_text()
    assert (k / "nomcap").exists() == bool(expected)
    for c, key in (("TT", "TC"), ("FF", "BC")):
        assert f"export {key}_LIB_FILES = $({key}_NLDM_LIB_FILES) /work/macros/ch_l0_{c.lower()}.lib" in cfg
        for vt in ("LVT", "SLVT"):
            assert (f"_AO_{vt}_{c}_" in cfg) == (vt in expected)
            if vt in expected:
                assert (k / "nomcap" / f"asap7sc7p5t_INVBUF_{vt}_{c}_nldm_220122.lib.gz").is_file()
    receipt = k / "KITLESS.json"
    assert KL.cached_kit(receipt, sha)["kit"] == str(k)
    with pytest.raises(KL.KitlessError, match="SHA"):
        KL.cached_kit(receipt, old)
    legacy = json.loads(receipt.read_text())
    del legacy["sources"]["timing_vts"]
    receipt.write_text(json.dumps(legacy))
    if expected:
        with pytest.raises(KL.KitlessError, match="mixed VT"):
            KL.cached_kit(receipt, sha)
    else:
        assert KL.cached_kit(receipt, sha)["kit"] == str(k)


def test_cached_kit_rechecks_odb_with_new_receipt(tmp_path):
    odb, sha, exp, don, mac = world(tmp_path)
    k = tmp_path / "kit"
    KL.build_kit(UNIT, odb, sha, k, [exp / "qwen_compute"], [don], [mac])
    receipt = k / "KITLESS.json"
    base = k / "base" / "6_final.odb"
    base.write_bytes(b"BUF_ASAP7_75t_L")
    with pytest.raises(KL.KitlessError, match="bytes differ"):
        KL.cached_kit(receipt, sha)
    base.unlink()
    with pytest.raises(KL.KitlessError, match="unreadable"):
        KL.cached_kit(receipt, sha)


# SIGN-HEAD 12-23 (#897 follow-up, PR-REVIEW-2): the insertion_ps_source label written by build_kit
def _ff_only_world(tmp_path, golden):
    odb, sha, exp, don, mac = world(tmp_path, sdc=golden)
    exd = exp / "qwen_compute" / ("%s__ax_%s" % (UNIT, sha[:10]))
    rec = json.loads((exd / "signoff.json").read_text())
    rec["policy"]["insertion_bound"] = None
    rec["policy"].update({"ff_vclk": "bound-ff", "ff_vclk_bound_ps": 202.5})
    (exd / "signoff.json").write_text(json.dumps(rec))
    text = "create_clock -name vclk -period 833\nset_clock_latency -source 250.0000 [get_clocks {vclk}]\n"
    if golden:
        (don / "constraint.sdc").write_text(text)
    else:
        (exd / "6_final.sdc").write_text(text)
    return odb, sha, exp, don, mac


def test_build_kit_labels_golden_sdc(tmp_path):
    odb, sha, exp, don, mac = _ff_only_world(tmp_path, True)
    k = Path(KL.build_kit(UNIT, odb, sha, tmp_path / "kit", [exp / "qwen_compute"], [don.parent], [mac])["kit"])
    lint = json.loads((k / "sdc_lint.json").read_text())
    assert (lint["insertion_ps"], lint["insertion_ff_ps"], lint["insertion_ps_source"]) == (250.0, 202.5, "golden SDC")
    assert not (k / "POSTROUTE_SDC.json").exists()


def test_build_kit_labels_post_route_sdc(tmp_path):
    odb, sha, exp, don, mac = _ff_only_world(tmp_path, False)
    k = Path(KL.build_kit(UNIT, odb, sha, tmp_path / "kit", [exp / "qwen_compute"], [], [mac], postroute_sdc=True)["kit"])
    lint = json.loads((k / "sdc_lint.json").read_text())
    assert lint["insertion_ps"] == 250.0 and lint["insertion_ps_source"] == "post-route SDC"
    assert (k / "POSTROUTE_SDC.json").is_file()


def test_build_kit_full_binding_source_is_record(tmp_path):
    odb, sha, exp, don, mac = world(tmp_path)
    k = Path(KL.build_kit(UNIT, odb, sha, tmp_path / "kit", [exp / "qwen_compute"], [don.parent], [mac])["kit"])
    assert json.loads((k / "sdc_lint.json").read_text())["insertion_ps_source"] == "record"


def test_build_kit_writes_signoff_flags_for_bound_ff_record(tmp_path):
    odb, sha, exp, don, mac = world(tmp_path)
    exd = exp / "qwen_compute" / ("%s__ax_%s" % (UNIT, sha[:10]))
    rec = json.loads((exd / "signoff.json").read_text())
    rec["policy"].update({"ff_vclk": "bound-ff", "ff_vclk_bound_ps": 202.5})
    (exd / "signoff.json").write_text(json.dumps(rec))
    k = Path(KL.build_kit(UNIT, odb, sha, tmp_path / "kit", [exp / "qwen_compute"], [don.parent], [mac])["kit"])
    assert json.loads((k / "signoff_flags.json").read_text()) == {"ff_vclk": "bound-ff", "ff_bound_ps": 202.5}
