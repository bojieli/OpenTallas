"""merged_net_witness: net-qualified SAME-PIN landing for the geometric SHORT check (S81-MDRC 12-01)."""
import json
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import pytest
import merged_gds_drc as M
import merged_net_witness as NW


def row(pn=None, cn=None, bind=None, cat="SHORT.M4", box=(0, 0, 4, 4)):
    return dict(category=cat, bbox_dbu=list(box), window=0, master="core", inst="i0", count=1,
                parent_nets={n: ["segment"] for n in (pn or [])}, child_nets={n: ["terminal"] for n in (cn or [])}, pin_binding=bind or {})


GOOD = {"p": {"core_net": "cn", "parent_net": "pn"}}


def test_same_pin_on_both_sides_is_a_landing():
    assert NW.witness(row(["pn"], ["cn"], GOOD)) == "p"


def test_foreign_parent_net_control_gates():
    assert NW.witness(row(["other"], ["cn"], GOOD)) is None


def test_foreign_core_net_control_gates():
    assert NW.witness(row(["pn"], ["other"], GOOD)) is None


def test_mixed_or_unresolved_owner_gates():
    assert NW.witness(row(["pn", "x"], ["cn"], GOOD)) is None
    assert NW.witness(row([], ["cn"], GOOD)) is None
    assert NW.witness(row(["pn"], [], GOOD)) is None


def test_pin_bound_to_other_parent_net_gates():
    bind = {"p": {"core_net": "cn", "parent_net": "elsewhere"}}
    assert NW.witness(row(["pn"], ["cn"], bind)) is None


def _out(tmp_path, rows, parent_sha="A"):
    out = tmp_path / "o"
    out.mkdir()
    marks = [dict(category=r["category"], bbox_dbu=r["bbox_dbu"], window=0, master="core", zone="HARDCORE", count=1) for r in rows]
    (out / "new_markers.jsonl").write_text("\n".join(json.dumps(m) for m in marks) + "\n")
    NW.write_witness(out, rows, parent_sha, {})
    return out


def cmp_for(rows):
    per = {}
    for r in rows:
        per.setdefault(r["category"], {"HARDCORE": 0})["HARDCORE"] += 1
    return dict(mode=M.FLAT_MODE, per_category=per, new_hardcore=len(rows))


def test_witnessed_markers_do_not_gate_foreign_ones_still_do(tmp_path):
    rows = [row(["pn"], ["cn"], GOOD, box=(0, 0, 4, 4)), row(["zz"], ["cn"], GOOD, box=(8, 0, 12, 4))]
    out = _out(tmp_path, rows)
    cmp = M.apply_witness(cmp_for(rows), out, "A")
    v = M.judge(cmp, {})
    assert v["verdict"] == "FAIL" and v["new_hardcore"] == 1 and v["same_pin_landings"] == {"SHORT.M4": 1}


def test_all_witnessed_passes(tmp_path):
    rows = [row(["pn"], ["cn"], GOOD)]
    out = _out(tmp_path, rows)
    v = M.judge(M.apply_witness(cmp_for(rows), out, "A"), {})
    assert v["verdict"] == "PASS" and v["same_pin_landings"] == {"SHORT.M4": 1}


def test_stale_witness_is_ignored(tmp_path):
    rows = [row(["pn"], ["cn"], GOOD)]
    out = _out(tmp_path, rows)
    assert M.judge(M.apply_witness(cmp_for(rows), out, "OTHER-DEF"), {})["verdict"] == "FAIL"
    (out / "new_markers.jsonl").write_text((out / "new_markers.jsonl").read_text() + "\n")
    assert M.judge(M.apply_witness(cmp_for(rows), out, "A"), {})["verdict"] == "FAIL"


def test_no_witness_file_is_unchanged(tmp_path):
    out = tmp_path / "o"
    out.mkdir()
    (out / "new_markers.jsonl").write_text("")
    rows = [row(["pn"], ["cn"], GOOD)]
    assert M.judge(M.apply_witness(cmp_for(rows), out, "A"), {})["verdict"] == "FAIL"


def test_default_is_on_and_off_switch_restores_old_judge(tmp_path, monkeypatch):
    rows = [row(["pn"], ["cn"], GOOD)]
    out = _out(tmp_path, rows)
    monkeypatch.delenv("OT_MDRC_NET_WITNESS", raising=False)
    assert M.judge(M.apply_witness(cmp_for(rows), out, "A"), {})["verdict"] == "PASS"
    monkeypatch.setenv("OT_MDRC_NET_WITNESS", "0")
    assert M.judge(M.apply_witness(cmp_for(rows), out, "A"), {})["verdict"] == "FAIL"


def test_negative_control_real_short_between_different_nets_gates(tmp_path):
    """parent net `pn` lands on core metal owned by net `foreign` that no instance pin binds to pn: a real short, must gate; a second marker of the same pin still waives"""
    short = row(["pn"], ["foreign"], {"p": {"core_net": "cn", "parent_net": "pn"}}, box=(0, 0, 4, 4))
    ok = row(["pn"], ["cn"], GOOD, box=(8, 0, 12, 4))
    rows = [short, ok]
    out = _out(tmp_path, rows)
    v = M.judge(M.apply_witness(cmp_for(rows), out, "A"), {})
    assert v["verdict"] == "FAIL" and v["gating_categories"] == {"SHORT.M4": 1} and v["same_pin_landings"] == {"SHORT.M4": 1}


@pytest.mark.parametrize("local", [False, True])
@pytest.mark.parametrize("staged", [False, True])
def test_parent_witness_uses_stream_tech(tmp_path, monkeypatch, local, staged):
    """Stack13 parent DEFs reference OT_PG_V4_M5_120, absent from the stock ASAP7 tech."""
    from types import SimpleNamespace

    if staged:
        (tmp_path / "stack.lef").write_text("VIA OT_PG_V4_M5_120\n")
    macro = tmp_path / "macro.lef"
    macro.touch()
    args = SimpleNamespace(out=str(tmp_path), parent_def=str(tmp_path / "parent.def"), core=[],
                           lef=[str(macro)], local=local, image="test", mem_gb=1)
    monkeypatch.setattr(NW.subprocess, "call", lambda *args, **kw: 1)
    assert NW.run(args) == 2  # Inspect the Tcl without launching OpenROAD.
    out = str(tmp_path) if local else "/out"
    lefdir = str(tmp_path / "witness_lefs") if local else "/lefs"
    lines = (tmp_path / "witness_parent.tcl").read_text().splitlines()
    assert lines[:-2] == ["read_lef " + path for path in M.stream_lefs(tmp_path, out) + [lefdir + "/macro.lef"]]
    assert lines[-2].startswith("read_def ")


# ---- NDR padding (COORD 12-18): CTS_NDR_0 with M1-M9 + Pad against the stack13 tech (M10-M13) makes read_def end with ODB-0421 ----
NDR_DEF = """VERSION 5.8 ;
DESIGN d ;
UNITS DISTANCE MICRONS 1000 ;
DIEAREA ( 0 0 ) ( 1000 1000 ) ;
NONDEFAULTRULES %d ;
%s
END NONDEFAULTRULES
COMPONENTS 0 ;
END COMPONENTS
NETS 0 ;
END NETS
END DESIGN
"""
NDR_M1_M9 = "    - CTS_NDR_0\n" + "".join("      + LAYER M%d WIDTH 18 SPACING 36\n" % i for i in range(1, 10)) + "      + LAYER Pad WIDTH 40 SPACING 80\n    ;"


def _tech(tmp_path):
    M.stage_stack(tmp_path)
    return (tmp_path / "stack.lef").read_text()


def test_tech_rules_come_from_the_stack13_lef(tmp_path):
    names = [r[0] for r in NW.tech_routing_rules(_tech(tmp_path))]
    assert names[:2] == ["M1", "M2"] and {"M10", "M11", "M12", "M13", "Pad"} <= set(names)
    assert not any(n.startswith("V") for n in names)          # cut layers are not routing layers


def test_pad_adds_missing_layers_with_tech_width_and_changes_nothing_else(tmp_path):
    d = tmp_path / "p.def"
    d.write_text(NDR_DEF % (1, NDR_M1_M9))
    before = d.read_bytes()
    pad = NW.pad_ndr(d, tmp_path / "pad.def", _tech(tmp_path))
    assert d.read_bytes() == before                           # the original is untouched
    assert pad["blocks"] == {"CTS_NDR_0": ["M10", "M11", "M12", "M13"]}
    old, new = d.read_text().splitlines(), (tmp_path / "pad.def").read_text().splitlines()
    added = [x for x in new if x not in old]
    assert added == ["      + LAYER M10 WIDTH 62 SPACING 62", "      + LAYER M11 WIDTH 62 SPACING 62",
                     "      + LAYER M12 WIDTH 360 SPACING 360", "      + LAYER M13 WIDTH 360 SPACING 360"]
    assert [x for x in new if x in old] == old                # every original line, in order
    assert new.index(added[0]) > new.index("      + LAYER Pad WIDTH 40 SPACING 80") and new[new.index(added[-1]) + 1] == "    ;"


def test_complete_or_absent_ndr_writes_nothing(tmp_path):
    full = NDR_M1_M9.replace("      + LAYER Pad", "".join("      + LAYER M%d WIDTH 62 SPACING 62\n" % i for i in range(10, 14)) + "      + LAYER Pad")
    for name, text in (("complete", NDR_DEF % (1, full)), ("absent", NDR_DEF.replace("NONDEFAULTRULES %d ;\n%s\nEND NONDEFAULTRULES\n", ""))):
        d = tmp_path / (name + ".def")
        d.write_text(text if name == "complete" else text)
        assert NW.pad_ndr(d, tmp_path / (name + "_pad.def"), _tech(tmp_path)) is None
        assert not (tmp_path / (name + "_pad.def")).exists()


def test_every_incomplete_block_is_padded_and_only_the_missing_layers(tmp_path):
    second = "    - OTHER\n      + LAYER M1 WIDTH 18 SPACING 36\n      + LAYER M13 WIDTH 360 SPACING 360\n    ;"
    d = tmp_path / "p.def"
    d.write_text(NDR_DEF % (2, NDR_M1_M9 + "\n" + second))
    pad = NW.pad_ndr(d, tmp_path / "pad.def", _tech(tmp_path))
    assert pad["blocks"]["CTS_NDR_0"] == ["M10", "M11", "M12", "M13"]
    assert pad["blocks"]["OTHER"] == ["M2", "M3", "M4", "M5", "M6", "M7", "M8", "M9", "M10", "M11", "M12", "Pad"]
    text = (tmp_path / "pad.def").read_text()
    assert text.count("LAYER M13 WIDTH 360") == 2 and text.count("LAYER M10 WIDTH 62") == 2


def test_run_reads_the_padded_copy_only_when_padding_was_needed(tmp_path, monkeypatch):
    from types import SimpleNamespace
    for pad_needed in (True, False):
        out = tmp_path / ("o%d" % pad_needed)
        out.mkdir()
        M.stage_stack(out)
        d = tmp_path / ("p%d.def" % pad_needed)
        d.write_text(NDR_DEF % (1, NDR_M1_M9))
        if not pad_needed:
            tech = (out / "stack.lef").read_text()
            layers = [r[0] for r in NW.tech_routing_rules(tech)]
            d.write_text(NDR_DEF % (1, "    - CTS_NDR_0\n" + "".join("      + LAYER %s WIDTH 18 SPACING 36\n" % l for l in layers) + "    ;"))
        macro = tmp_path / "m.lef"; macro.touch()
        args = SimpleNamespace(out=str(out), parent_def=str(d), core=[], lef=[str(macro)], local=False, image="t", mem_gb=1)
        monkeypatch.setattr(NW.subprocess, "call", lambda *a, **k: 1)
        assert NW.run(args) == 2
        rd = [l for l in (out / "witness_parent.tcl").read_text().splitlines() if l.startswith("read_def")][0]
        if pad_needed:
            assert rd == "read_def /out/parent_ndrpad.def" and (out / "parent_ndrpad.def").is_file() and (out / "ndr_pad.json").is_file()
            assert json.loads((out / "ndr_pad.json").read_text())["blocks"] == {"CTS_NDR_0": ["M10", "M11", "M12", "M13"]}
        else:
            assert rd == "read_def /pdef/%s" % d.name and not (out / "parent_ndrpad.def").exists() and not (out / "ndr_pad.json").exists()


@pytest.mark.skipif(not os.environ.get("OT_TEST_ORFS_IMAGE"), reason="needs the ORFS image (docker); set OT_TEST_ORFS_IMAGE")
def test_openroad_reads_the_padded_def_and_rejects_the_original(tmp_path):
    """the real reader: ODB-0421 before the pad, a clean read after it (same image and tech the witness uses)"""
    import subprocess
    out = tmp_path / "o"; out.mkdir()
    M.stage_stack(out)
    d = out / "orig.def"
    d.write_text(NDR_DEF % (1, NDR_M1_M9))
    pad = NW.pad_ndr(d, out / "pad.def", (out / "stack.lef").read_text())
    assert pad
    plat = "/OpenROAD-flow-scripts/flow/platforms/asap7/lef/"
    res = {}
    for name in ("orig", "pad"):
        (out / (name + ".tcl")).write_text("read_lef /o/stack.lef\nread_def /o/%s.def\n" % name)
        p = subprocess.run(["docker", "run", "--rm", "--network", "none", "-u", "%d:%d" % (os.getuid(), os.getgid()), "-v", "%s:/o" % out,
                            os.environ["OT_TEST_ORFS_IMAGE"], "/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad", "-no_init", "-exit", "/o/%s.tcl" % name],
                           capture_output=True, text=True)
        res[name] = p.stdout + p.stderr
    assert "ODB-0421" in res["orig"] and "ODB-0387" in res["orig"]
    assert "ODB-0421" not in res["pad"] and "ODB-0387" not in res["pad"]


def _run_witness(tmp_path, monkeypatch, defpath, out):
    """NW.run with the container call replaced: it 'succeeds' (writes the done marker and an empty ownership table)"""
    from types import SimpleNamespace
    macro = tmp_path / "m.lef"; macro.touch()
    (out / "new_markers.jsonl").write_text("")

    def fake(cmd, stdout=None, stderr=None, **kw):
        (out / "net_ownership.json").write_text("[]")
        stdout.write("OT_NW_DONE\n"); stdout.flush()
        return 0
    monkeypatch.setattr(NW.subprocess, "call", fake)
    args = SimpleNamespace(out=str(out), parent_def=str(defpath), core=[], lef=[str(macro)], local=False, image="t", mem_gb=1)
    return NW.run(args)


def test_witness_is_bound_to_the_original_def_sha_not_the_padded_copy(tmp_path, monkeypatch):
    """verdict binding: merged_gds_drc compares net_witness.json parent_def_sha256 with the sha of the DEF it was given; a witness computed on
    the padded copy must still carry the ORIGINAL sha (a mutant taking it from the padded copy survived the suite before this test)"""
    out = tmp_path / "o"; out.mkdir()
    M.stage_stack(out)
    d = tmp_path / "p.def"
    d.write_text(NDR_DEF % (1, NDR_M1_M9))
    assert _run_witness(tmp_path, monkeypatch, d, out) == 0
    padded = out / "parent_ndrpad.def"
    assert padded.is_file() and NW.sha256_file(padded) != NW.sha256_file(d)
    rec = json.loads((out / "net_witness.json").read_text())
    assert rec["parent_def_sha256"] == NW.sha256_file(d) != NW.sha256_file(padded)
    assert json.loads((out / "ndr_pad.json").read_text())["source_def_sha256"] == NW.sha256_file(d)
    # the same function the merged-DRC judge uses to accept or ignore a witness
    assert NW.load_valid(out, NW.sha256_file(d)) is not None and NW.load_valid(out, NW.sha256_file(padded)) is None


def test_stale_pad_files_are_removed_when_the_next_run_needs_no_pad(tmp_path, monkeypatch):
    out = tmp_path / "o"; out.mkdir()
    M.stage_stack(out)
    d = tmp_path / "p.def"
    d.write_text(NDR_DEF % (1, NDR_M1_M9))
    assert _run_witness(tmp_path, monkeypatch, d, out) == 0
    assert (out / "ndr_pad.json").is_file() and (out / "parent_ndrpad.def").is_file()
    layers = [r[0] for r in NW.tech_routing_rules((out / "stack.lef").read_text())]
    d.write_text(NDR_DEF % (1, "    - CTS_NDR_0\n" + "".join("      + LAYER %s WIDTH 18 SPACING 36\n" % l for l in layers) + "    ;"))
    assert _run_witness(tmp_path, monkeypatch, d, out) == 0
    assert not (out / "ndr_pad.json").exists() and not (out / "parent_ndrpad.def").exists()
    assert "read_def /pdef/p.def" in (out / "witness_parent.tcl").read_text()


def test_semicolon_on_the_last_layer_line_is_padded_not_silently_skipped(tmp_path):
    inline = NDR_M1_M9.rsplit("\n    ;", 1)[0] + " ;"                 # '+ LAYER Pad WIDTH 40 SPACING 80 ;'
    assert inline.endswith("SPACING 80 ;")
    d = tmp_path / "p.def"
    d.write_text(NDR_DEF % (1, inline))
    pad = NW.pad_ndr(d, tmp_path / "pad.def", _tech(tmp_path))
    assert pad and pad["blocks"] == {"CTS_NDR_0": ["M10", "M11", "M12", "M13"]}
    new = (tmp_path / "pad.def").read_text()
    assert new != d.read_text() and "LAYER M13 WIDTH 360" in new and "WIDTH 40 SPACING 80\n" in new and "\n    ;\nEND NONDEFAULTRULES" in new
    assert new.count(";") == d.read_text().count(";")                 # exactly one terminator per rule, moved not duplicated


def test_a_pad_that_was_not_made_is_refused_loudly(tmp_path):
    d = tmp_path / "p.def"
    d.write_text((NDR_DEF % (1, NDR_M1_M9)).replace("\n    ;", "\n      + MINCUTS V1 2"))       # block never terminated: nothing can be inserted
    with pytest.raises(ValueError, match="refusing to read a copy that is not padded"):
        NW.pad_ndr(d, tmp_path / "pad.def", _tech(tmp_path))


def test_spacing_falls_back_to_pitch_minus_width_and_prefers_a_plain_spacing():
    lef = ("LAYER Ma\n TYPE ROUTING ;\n PITCH 0.100 0.100 ;\n WIDTH 0.030 ;\nEND Ma\n"
           "LAYER Mb\n TYPE ROUTING ;\n PITCH 0.100 0.100 ;\n WIDTH 0.030 ;\n SPACING 0.045 ;\nEND Mb\n"
           "LAYER Vc\n TYPE CUT ;\n WIDTH 0.030 ;\nEND Vc\n"
           "  LAYER LEF58_X STRING ;\n")
    r = {n: (w, s) for n, w, s in NW.tech_routing_rules(lef)}
    assert r == {"Ma": (0.03, pytest.approx(0.07)), "Mb": (0.03, 0.045)}
