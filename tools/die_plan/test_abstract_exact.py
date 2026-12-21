"""abstract_exact: blanket M4/M5 OBS -> exact metal grown / merged / clipped, M1-M3 + pins untouched; PRECHECK
ABSTRACT-BLANKET-OBS report-only; merged_gds_drc verdict rules."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import abstract_exact as AE  # noqa: E402
import merged_gds_drc as MG  # noqa: E402

HEAD = """VERSION 5.8 ;
MACRO core
  CLASS BLOCK ;
  SIZE 100 BY 50 ;
  PIN a
    DIRECTION INPUT ;
    USE SIGNAL ;
    PORT
      LAYER M4 ;
        RECT  0 20 0.5 20.024 ;
    END
  END a
  PIN VDD
    DIRECTION INOUT ;
    USE POWER ;
    PORT
      LAYER M5 ;
        RECT  12 1 12.12 49 ;
    END
  END VDD
  PIN VSS
    DIRECTION INOUT ;
    USE GROUND ;
    PORT
      LAYER M5 ;
        RECT  14 1 14.12 49 ;
    END
  END VSS
"""


def blanket():
    return HEAD + "  OBS\n" + "".join(f"    LAYER M{i} ;\n     RECT  0 0 100 50 ;\n" for i in range(1, 6)) + "  END\nEND core\n"


def exact(m4=("1 10 30 10.024", "99.99 30 100 30.024"), m5=("20 1 20.024 49",)):
    body = "".join(f"    LAYER M{i} ;\n     RECT  0 0 100 50 ;\n" for i in range(1, 4))
    body += "    LAYER M4 ;\n" + "".join(f"     RECT  {r} ;\n" for r in m4)
    body += "    LAYER M5 ;\n" + "".join(f"     RECT  {r} ;\n" for r in m5)
    return HEAD + "  OBS\n" + body + "  END\nEND core\n"


def _obs(path):
    W, H, obs, _ = AE.layer_rects(path)
    return obs


def test_form_replaces_blanket_routing_layers_only(tmp_path):
    b, d, o, r = tmp_path / "b.lef", tmp_path / "d.lef", tmp_path / "o.lef", tmp_path / "r.json"
    b.write_text(blanket())
    d.write_text(exact())
    assert AE.form(b, d, o, r) == 0
    rec = json.loads(r.read_text())
    assert rec["layers"] == ["M4", "M5"] and rec["check_ok"] and rec["verdict"] == "OK"
    obs = _obs(o)
    for L in ("M1", "M2", "M3"):                                 # M1-M3 stay blanket
        assert obs[L] == [(0, 0, 100000, 50000)]
    # M4 grown by the pitch (0.048) and clipped to the outline; nothing outside 0..100 x 0..50
    assert all(0 <= r[0] and r[2] <= 100000 and 0 <= r[1] and r[3] <= 50000 for L in ("M4", "M5") for r in obs[L])
    assert any(r[0] == 952 and r[2] == 30048 for r in obs["M4"])
    assert rec["obs_after"]["M4"][0] < 5 and rec["obs_after"]["M5"][0] < 5
    assert o.read_text().split("  OBS")[0] == b.read_text().split("  OBS")[0]       # pins / SIZE byte-identical
    assert rec["pins_without_access"] == []


def test_pin_own_shape_cut_only_foreign_metal_stays(tmp_path):
    """v3 (Fable 11-25): only the signal pin's own shape is cut; foreign metal 30 nm away stays OBS; no sliver < min width"""
    b, d, o, r = tmp_path / "b.lef", tmp_path / "d.lef", tmp_path / "o.lef", tmp_path / "r.json"
    b.write_text(blanket())
    d.write_text(exact(m4=("0.53 19.99 3 20.03",)))              # foreign metal 30 nm right of pin a
    assert AE.form(b, d, o, r) == 0
    pin = (0, 20000, 500, 20024)
    obs = _obs(o)["M4"]
    assert not any(q[0] < pin[2] and q[2] > pin[0] and q[1] < pin[3] and q[3] > pin[1] for q in obs)
    covered = AE.K.union_minus([(530, 19990, 3000, 20030)], obs)
    assert covered == []                                         # the foreign metal is fully OBS
    assert all(min(q[2] - q[0], q[3] - q[1]) >= 24 for q in obs)


def test_dense_layer_is_not_replaced(tmp_path):
    b, d, o, r = tmp_path / "b.lef", tmp_path / "d.lef", tmp_path / "o.lef", tmp_path / "r.json"
    b.write_text(blanket())
    d.write_text(exact(m4=("0 0 100 30",), m5=("20 1 20.024 49",)))   # M4 60 % real metal: stays blanket
    assert AE.form(b, d, o, r) == 0
    assert json.loads(r.read_text())["layers"] == ["M5"]
    assert _obs(o)["M4"] == [(0, 0, 100000, 50000)]


def test_nothing_to_do(tmp_path):
    b, d, o = tmp_path / "b.lef", tmp_path / "d.lef", tmp_path / "o.lef"
    d.write_text(exact())
    b.write_text(exact())
    assert AE.form(b, d, o) == 1 and not o.exists()


def test_precheck_report_only(tmp_path):
    (tmp_path / "v").mkdir()
    (tmp_path / "v" / "core.lef").write_text(blanket())
    (tmp_path / "v" / "ok.lef").write_text(exact())
    raw = {"die": "kv", "partition_types": {
        "t1": {"hard_cores": [{"inst": "u0", "lef": "v/core.lef"}, {"inst": "u1", "lef": "v/ok.lef"}]},
        "t2": {"hard_cores": [{"inst": "u0", "lef": "physical/asap7_memory_macros/x/x.lef"}]}}}
    f = AE.findings(raw, str(tmp_path))
    warn = [x for x in f if x.startswith("WARN ABSTRACT-BLANKET-OBS")]
    assert len(warn) == 1 and "kv/core" in warn[0] and "M4 100%/1 rect" in warn[0]
    assert not any(x.startswith("FAIL") for x in f)
    assert f[-1] == "LIST ABSTRACT-BLANKET-OBS die kv hard-core views 2 blanket 1"


def test_merged_gds_verdict():
    cells = {"filled": {"m": "/out/core_m.gds"}, "missing": [], "empty_allowed": []}
    clean = {"new_hardcore": 0, "new_parent": 3}
    assert MG.judge(clean, cells)["verdict"] == "NOT-FLAT"
    clean["mode"] = MG.FLAT_MODE
    assert MG.judge(clean, cells)["verdict"] == "PASS"
    assert MG.judge(dict(clean, new_hardcore=2), cells)["verdict"] == "FAIL"
    assert MG.judge(clean, dict(cells, missing=["x"]))["verdict"] == "FAIL"


def test_merged_gds_gate_required_only_for_exact_views(tmp_path):
    b, d = tmp_path / "b.lef", tmp_path / "d.lef"
    b.write_text(blanket())
    d.write_text(exact(m4=tuple("%d 10 %d 10.024" % (i, i + 1) for i in range(1, 20, 2))))
    kit = tmp_path / "kit"
    (kit / "macros").mkdir(parents=True)
    assert MG.gate_check(kit) is None                                # no views at all
    (kit / "macros" / "core.lef").write_text(blanket())
    # KIT-BIND 12-06 (merged_gds_drc.kit_plan): a hard LOGIC core takes the gate with a blanket view too; without a core GDS for these LEF
    # bytes the answer is NOT RUN (never judged as an empty cell).  Generated memories stay outside the gate.
    assert not MG.needs_gate(kit / "macros" / "core.lef")
    g0 = MG.gate_check(kit)
    assert g0["verdict"] == "NOT RUN" and g0["no_core_gds"] == ["core.lef"]
    mem = tmp_path / "memkit"
    (mem / "macros").mkdir(parents=True)
    (mem / "macros" / "ot_sram_1r1w2c_64x546_m1.lef").write_text(blanket().replace("MACRO core", "MACRO ot_sram_1r1w2c_64x546_m1").replace("END core", "END ot_sram_1r1w2c_64x546_m1"))
    assert MG.gate_check(mem) is None                                # a generated memory: no merged-DRC gate
    assert AE.form(b, d, kit / "macros" / "core.lef") == 0          # the exact form: the parent may route over the core
    assert MG.needs_gate(kit / "macros" / "core.lef")
    g = MG.gate_check(kit)
    assert g["verdict"] == "NOT RUN"                                 # blocks until the merged-GDS DRC ran
    (kit / "merged_gds_drc").mkdir()
    verdict = kit / "merged_gds_drc" / "verdict.json"
    verdict.write_text(json.dumps({"verdict": "PASS", "new_hardcore": 0}))
    assert MG.gate_check(kit)["verdict"] == "NOT RUN"
    verdict.write_text(json.dumps({"verdict": "PASS", "mode": MG.FLAT_MODE, "new_hardcore": 0}))
    assert MG.gate_check(kit)["verdict"] == "NOT RUN"                # FABLE-INDEP: an unbound PASS (no parent DEF/deck/tool/core binding) never counts
    import hashlib
    pdef = kit / "run" / "results" / "asap7" / "x" / "base" / "6_final.def"
    pdef.parent.mkdir(parents=True)
    pdef.write_text("DEF")
    verdict.write_text(json.dumps({"verdict": "PASS", "mode": MG.FLAT_MODE, "new_hardcore": 0, "parent_def_sha256": hashlib.sha256(b"DEF").hexdigest(),
                                   "deck_sha256": MG.PINNED_BEOL_DECK_SHA256, "deck": "beol", "halo_um": 1.0, "allow_empty": "core",
                                   "tool_sha256": MG.tool_sha256(), "core_sha256": {}}))
    # CORRIDOR-GATE 12-05: this kit has no core GDS for the gated view, so even a fully bound PASS is NOT RUN (the core would have been
    # judged as an empty cell).  The bound PASS with a core layout is covered by test_merged_report_only / test_corridor_gate_merged.
    g = MG.gate_check(kit)
    assert g["verdict"] == "NOT RUN" and g["no_core_gds"] == ["core.lef"]
    verdict.write_text(json.dumps({"verdict": "ERROR"}))
    assert MG.gate_check(kit)["verdict"] == "NOT RUN"
    kp = MG.kit_plan(kit)
    assert kp["required"] and kp["allow_empty"] == "core"             # no core.gds beside the view yet


def test_signoff_merged_gds_guard_blocks_under_every_profile(monkeypatch):
    import signoff
    monkeypatch.delenv("OT_MERGED_DRC_BLOCKS_SIGNOFF", raising=False)
    # a merged DRC that RAN and FAILED blocks under every profile
    rec = {"verdict": "SIGNED", "reasons": [], "local_verdict": "SIGNED",
           "checks": {"merged_gds_drc": {"verdict": "FAIL"}}}
    signoff.merged_gds_guard(rec)
    assert rec["verdict"] == "NOT SIGNED" and rec["local_verdict"] == "NOT SIGNED"
    assert rec["reasons"][-1].startswith("merged_gds_drc: FAIL")
    # STAGE-3 12-06: one that has NOT RUN (missing core GDS, no verdict) is pending stage 3 and does not change the stage 1 / 2 verdict
    rec = {"verdict": "SIGNED", "reasons": ["merged_gds_drc: NOT RUN (old)"], "local_verdict": "SIGNED",
           "checks": {"merged_gds_drc": {"verdict": "NOT RUN", "reason": "gated view(s) ['qfd_tile_nk_a0c.lef'] have no core GDS"}}}
    signoff.merged_gds_guard(rec)
    assert rec["verdict"] == "SIGNED" and rec["local_verdict"] == "SIGNED" and rec["reasons"] == []
    assert rec["stage3_pending"] == ["merged_gds_drc"] and "stage 3, pending" in rec["advisories"][-1] and "no core GDS" in rec["advisories"][-1]
    assert rec["checks"]["merged_gds_drc"]["verdict"] == "NOT RUN"            # the check itself still says NOT RUN: the counter's own rule reads it
    bad = {"verdict": "NOT SIGNED", "reasons": ["setup_tt: FAIL WNS -100"], "checks": {"merged_gds_drc": {"verdict": "NOT RUN"}}}
    assert signoff.merged_gds_guard(bad)["verdict"] == "NOT SIGNED" and bad["reasons"] == ["setup_tt: FAIL WNS -100"]   # never upgrades a failed record
    only = {"verdict": "NOT SIGNED", "reasons": ["merged_gds_drc: NOT RUN"], "checks": {"merged_gds_drc": {"verdict": "NOT RUN"}}}   # legacy profile record
    assert signoff.merged_gds_guard(only)["verdict"] == "SIGNED" and only["stage3_pending"] == ["merged_gds_drc"]
    monkeypatch.setenv("OT_MERGED_DRC_BLOCKS_SIGNOFF", "1")
    old = {"verdict": "SIGNED", "reasons": [], "checks": {"merged_gds_drc": {"verdict": "NOT RUN"}}}
    assert signoff.merged_gds_guard(old)["verdict"] == "NOT SIGNED"
    monkeypatch.delenv("OT_MERGED_DRC_BLOCKS_SIGNOFF")
    ok = {"verdict": "SIGNED", "reasons": [], "checks": {"merged_gds_drc": {"verdict": "PASS"}}}
    assert signoff.merged_gds_guard(ok)["verdict"] == "SIGNED"
    none = {"verdict": "SIGNED", "reasons": [], "checks": {}}
    assert signoff.merged_gds_guard(none)["verdict"] == "SIGNED"


def test_macro_name_skips_propertydefinitions(tmp_path):
    p = tmp_path / "m.lef"
    p.write_text("VERSION 5.8 ;\nPROPERTYDEFINITIONS\n  MACRO width INTEGER ;\nEND PROPERTYDEFINITIONS\nMACRO real_core\n  CLASS BLOCK ;\nEND real_core\n")
    assert MG.macro_name(p) == "real_core"


def test_stale_non_blanket_layer_is_replaced(tmp_path):
    """STALE-OBS 11-25 (hd_host_e): a non-blanket M6 OBS from another build that misses real metal of the signed DB is
    replaced by the exact one; a non-blanket layer that covers all real metal is left alone"""
    b, d, o, r = tmp_path / "b.lef", tmp_path / "d.lef", tmp_path / "o.lef", tmp_path / "r.json"
    stale6 = "    LAYER M6 ;\n     RECT  50 40 60 40.032 ;\n    LAYER M7 ;\n     RECT  0 0 100 50 ;\n  END\nEND core\n"
    b.write_text(blanket().replace("  END\nEND core\n", stale6))
    real6 = "    LAYER M6 ;\n     RECT  30 2.128 80 2.16 ;\n    LAYER M7 ;\n     RECT  5 5 5.032 20 ;\n  END\nEND core\n"
    d.write_text(exact().replace("  END\nEND core\n", real6))
    assert AE.stale_layers(b, d) == {"M6": dict(uncovered=1, metal_rects=1, uncovered_pct=100.0,
                                                example_nm=[30000, 2128, 80000, 2160])}
    assert AE.form(b, d, o, r) == 0
    rec = json.loads(r.read_text())
    assert rec["layers"] == ["M4", "M5", "M6"] and rec["schema"].endswith("v4")
    m6 = _obs(o)["M6"]
    assert AE.uncovered(m6, [(30000, 2128, 80000, 2160)]) == []          # the real wire is OBS now
    assert not AE.uncovered([(50000, 40000, 60000, 40032)], m6) == []    # the stale rect is gone
    assert _obs(o)["M7"] == [(0, 0, 100000, 50000)]                      # M7 covered all real metal: untouched


def test_pin_eol_own_wire_merged_and_keepout_clear(tmp_path):
    """PIN-EOL 11-25 (col_h9_r2 Lef58EolKeepOut): exact export puts the pin's own wire beyond the 0.084 pin sliver in OBS;
    v4 merges it into the pin, keeps grown OBS out of the 0.048 line-end band, keeps real foreign metal 50 nm past the end"""
    b, d, o, r = tmp_path / "b.lef", tmp_path / "d.lef", tmp_path / "o.lef", tmp_path / "r.json"
    b.write_text(blanket())
    hd = HEAD.replace("RECT  0 20 0.5 20.024", "RECT  0 20 0.084 20.024")
    body = "".join(f"    LAYER M{i} ;\n     RECT  0 0 100 50 ;\n" for i in range(1, 4))
    body += "    LAYER M4 ;\n     RECT  0.016 20 0.131 20.024 ;\n     RECT  0.181 20 3 20.024 ;\n"
    body += "    LAYER M5 ;\n     RECT  20 1 20.024 49 ;\n"
    d.write_text(hd + "  OBS\n" + body + "  END\nEND core\n")
    b.write_text(hd + blanket()[len(HEAD):])
    assert AE.pin_eol_findings(d)["M4"]["pins"] == 1               # the raw export has the defect
    assert AE.form(b, d, o, r) == 0
    rec = json.loads(r.read_text())
    assert rec["pin_wire_merge"]["merged_rects"] == 1 and rec["pin_rects_added"] == 1
    assert rec["pin_eol"] == {} and AE.pin_eol_findings(o) == {}
    assert rec["real_metal_exposed_um2"] == {}
    _, _, _, pins = AE.layer_rects(o)
    assert (16, 20000, 131, 20024) in pins["M4"]


def test_pin_eol_fix_moves_only_the_short_stub(tmp_path):
    """pin-eol-fix on a foreign view: the 0.016-0.131 stub on pin a's track and width moves into pin a; the separate wire at
    0.181 and everything else stays"""
    src, out = tmp_path / "v.lef", tmp_path / "o.lef"
    hd = HEAD.replace("RECT  0 20 0.5 20.024", "RECT  0 20 0.084 20.024")
    body = "    LAYER M4 ;\n     RECT  0.016 20 0.131 20.024 ;\n     RECT  0.181 20 3 20.024 ;\n"
    src.write_text(hd + "  OBS\n" + body + "  END\nEND core\n")
    rep = AE.pin_eol_fix(src, out)
    assert rep["moved"] == 1 and rep["before"]["M4"]["pins"] == 1 and rep["after"] == {}
    _, _, obs, pins = AE.layer_rects(out)
    assert obs["M4"] == [(181, 20000, 3000, 20024)] and (16, 20000, 131, 20024) in pins["M4"]


def test_pin_stack_becomes_pin_shape(tmp_path):
    """PIN-STACK 11-25 (hd_host_e in_data[127]): the core's own M6 via pad over an M5 pin, from the signed DEF, is PIN geometry
    of that pin, not OBS over it"""
    b, d, o, r, s = (tmp_path / n for n in ("b.lef", "d.lef", "o.lef", "r.json", "s.json"))
    b.write_text(blanket())
    hd = HEAD.replace("LAYER M4 ;\n        RECT  0 20 0.5 20.024", "LAYER M5 ;\n        RECT  50 0 50.024 0.192")
    body = "".join(f"    LAYER M{i} ;\n     RECT  0 0 100 50 ;\n" for i in range(1, 5))
    body += "    LAYER M5 ;\n     RECT  50 0.16 50.024 0.251 ;\n     RECT  20 1 20.024 49 ;\n"
    body += "    LAYER M6 ;\n     RECT  49.977 0.208 50.05 0.24 ;\n"
    d.write_text(hd + "  OBS\n" + body + "  END\nEND core\n")
    b.write_text(hd + "  OBS\n" + "".join(f"    LAYER M{i} ;\n     RECT  0 0 100 50 ;\n" for i in range(1, 7)) + "  END\nEND core\n")
    s.write_text(json.dumps({"a": {"pin": [["M5", 50000, 0, 50024, 192]], "stack": [["M6", 49988, 208, 50028, 240]]}}))
    assert AE.form(b, d, o, r, "M5,M6", str(s)) == 0
    rec = json.loads(r.read_text())
    assert rec["pin_stack_rects"] == 1 and rec["real_metal_exposed_um2"] == {}
    _, _, obs, pins = AE.layer_rects(o)
    assert AE.uncovered(pins["M6"], [(49977, 208, 50050, 240)]) == []          # whole real pad is pin (enclosure merged)
    assert not any(q[0] < 50024 and q[2] > 50000 and q[1] < 240 and q[3] > 208 for q in obs.get("M6", []))


def test_pin_eol_repair_removes_only_duplicate_signal_pin_obs(tmp_path):
    base, fixed = tmp_path / "base.lef", tmp_path / "fixed.lef"
    lef = exact(m4=("0.495 19.9 0.535 20.024", "0.823 20 0.847 20.024"))
    duplicate = "        RECT  0.495 19.9 0.535 20.024 ;\n"
    lef = lef.replace("  END a\n", "    PORT\n      LAYER M4 ;\n" + duplicate + "    END\n  END a\n")
    base.write_text(lef)
    assert AE.pin_eol_findings(base)["M4"]["pins"] == 1
    assert AE.pin_eol_fix(base, fixed)["after"] == {}
    assert fixed.read_text() == lef.replace("\n     RECT  0.495 19.9 0.535 20.024 ;", "")


def test_enclosed_stack_patch():
    # XRT1 lo_d[500] has a 7nm patch on its vertical M5 wire.
    wire = "        RECT  37.008 0.068 37.032 0.23 ;\n"
    patch = "        RECT  37.008 0.223 37.032 0.230 ;\n"
    base = ["PIN lo_d[500]\n", "PORT\n", "LAYER M5 ;\n", wire, "    END\n", "END lo_d[500]\n"]
    generated = []
    lines, n = AE.add_pin_stack(base, {"lo_d[500]": {"stack": [["M5", 37008, 223, 37032, 230]]}}, {"M5"}, generated)
    assert generated == [patch] and n == 1
    # Wire merging flattens the two same-layer groups into one.
    lines = base[:4] + generated + base[4:]
    out, proof = AE.omit_enclosed_stack_rects(lines, generated)
    assert out == base
    assert proof == [dict(pin="lo_d[500]", layer="M5", rect_nm=(37008, 223, 37032, 230),
                          inside_nm=(37008, 68, 37032, 230))]
    # Even an identical base rectangle is never eligible for removal.
    assert patch is not generated[0]
    assert AE.omit_enclosed_stack_rects(base[:4] + [patch] + generated + base[4:], generated)[0].count(patch) == 1


def test_stack_patch_requires_complete_unambiguous_same_port_coverage():
    prefix = ["PIN a", "PORT", "LAYER M5 ;", "RECT 0 0 1 1 ;"]
    patch = "RECT 0 0 1 0.007 ;"
    for boundary, candidate in [
        (["END", "PORT", "LAYER M5 ;"], patch),
        (["END", "END a", "PIN b", "PORT", "LAYER M5 ;"], patch),
        (["LAYER M4 ;"], patch),
        ([], "RECT 0 0 1.001 0.007 ;"),
        ([], "RECT 0 0 1.0004 0.007 ;"),
        ([], "RECT MASK 1 0 0 1 0.007 ;"),
        ([], "RECT 0 0 1 1 ;"),
    ]:
        rows = prefix + boundary + [candidate, "END", "END a"]
        assert AE.omit_enclosed_stack_rects(rows, [candidate]) == (rows, [])


def _vs_window():
    # S81 VS u[234] and the u[252] M4 jog translated to the fixture pin.
    # Include real metal 36 nm away, inside the wider keepout, and a V4 cut.
    return exact(m4=("0.037 19.904 0.179 19.928", "0.313 20.060 0.455 20.084"),
                 m5=("0.037 19.904 0.061 19.928",)).replace("0.5 20.024", "0.569 20.024").replace(
        "  OBS\n", "  OBS\n    LAYER V4 ;\n     RECT  0.048 19.904 0.072 19.928 ;\n")


def test_regrow_wide_obs_vs_window(tmp_path):
    import hashlib
    src, default, opt = [tmp_path / n for n in ("src", "default", "opt")]
    src.write_text(_vs_window())
    AE.regrow(src, default, ["M4", "M5"])
    assert hashlib.sha256(default.read_bytes()).hexdigest() == "26664feb1d2d2375c65f8c04f444e16045e906d9f323ed44b78731fa88e5be83"
    assert (0, 19856, 227, 19952) in _obs(default)["M4"]
    AE.regrow(src, opt, ["M4", "M5"], wide_obs_clearance=True)
    old, new = _obs(src), _obs(opt)
    assert not AE.K.union_minus(old["M4"], new["M4"])
    assert (37, 19904, 179, 19928) in new["M4"]
    assert (313, 20060, 455, 20084) in new["M4"]
    assert max(r[3] for r in new["M4"] if r[1] < 20000) == 19928
    assert _obs(default)["M5"] == new["M5"]   # adjacent-layer pin access stays unchanged
    assert old["V4"] == new["V4"]
    assert src.read_text().split("  OBS")[0] == opt.read_text().split("  OBS")[0]


def test_wide_obs_cli_transposed_m5(tmp_path):
    # Rotate the same geometry to M5, with an M4 routing layer in the detail.
    src, detail, out, rec = [tmp_path / n for n in ("src", "detail", "out", "receipt")]
    def rotate(text):
        return text.replace("LAYER M4", "LAYER TMP").replace("LAYER M5", "LAYER M4").replace(
            "LAYER TMP", "LAYER M5").replace("0 20 0.5 20.024", "20 0 20.024 0.5")
    src.write_text(rotate(blanket()))
    detail.write_text(rotate(exact(m4=("19.904 0.037 19.928 0.179",))))
    args = ["form", "--base", str(src), "--detail", str(detail), "--out", str(out), "--receipt", str(rec)]
    assert AE.main(args) == 0
    assert "wide_obs_clearance_nm" not in json.loads(rec.read_text())
    assert (19856, 0, 19952, 227) in _obs(out)["M5"]
    assert AE.main(args + ["--wide-obs-clearance"]) == 0
    assert json.loads(rec.read_text())["wide_obs_clearance_nm"] == {"M4": 72, "M5": 72}
    assert max(r[2] for r in _obs(out)["M5"] if r[0] < 20000) == 19928


def test_vs_spacing_replay(tmp_path):
    """Replay the T72 violation with the unchanged VS pin, neighbors and parent route.
    The remote VQ endpoint is represented by a BTerm outside the spacing window.
    """
    import shutil
    import subprocess
    import pytest

    root = Path(__file__).resolve().parent
    fixture = root / "fixtures/t72_vs_m4"
    tech = root.parents[1] / "physical/common_flow/stack13/stack13.lef"
    exact = fixture / "exact.lef"
    if not shutil.which("openroad"):
        pytest.skip("OpenROAD required for the one-net DRC replay")
    for wide in (False, True):
        lef = tmp_path / f"{wide}.lef"
        AE.regrow(exact, lef, ["M4"], wide_obs_clearance=wide)
        assert not AE.K.union_minus(_obs(exact)["M4"], _obs(lef)["M4"])
        assert lef.read_text().split("  OBS")[0] == exact.read_text().split("  OBS")[0]
        rpt = lef.with_suffix(".rpt")
        tcl = lef.with_suffix(".tcl")
        tcl.write_text(f"""read_lef {{{tech}}}
read_lef {{{lef}}}
read_def {{{fixture / 'clip.def'}}}
source {{{fixture / 'make_tracks.tcl'}}}
set_routing_layers -signal M2-M11
pin_access
drt::check_drc -output_file {{{rpt}}}
""")
        subprocess.run(["openroad", "-threads", "1", "-exit", "-no_init", str(tcl)], check=True, cwd=tmp_path)
        text = rpt.read_text().strip()
        if wide:
            assert not text
        else:
            assert text.count("violation type: Metal Spacing") == 1
            assert "(596.0650, 494.7240) - (596.2920, 494.7720) on Layer M4" in text
