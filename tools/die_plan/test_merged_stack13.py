"""Standalone Stack13 flat-window diagnostics. The KLayout tests need its Python package."""
import json
import shutil
import subprocess
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import merged_gds_drc as M


def args(out):
    return SimpleNamespace(out=str(out), deck="stack13-full", lef=[], design="P", parent_def="p.def",
                           halo_um=1., allow_empty="", mem_gb=128)


def test_pinned_inputs_and_scheduler(tmp_path):
    M.stage_stack(tmp_path)
    a = args(tmp_path)
    paths = dict(out="/out", lefs="/lef", tool="/tool", pdef="/parent")
    script = M.build_script(a, [], paths)
    assert "/out/stack.lydrc" in script and M.DECK not in script and "large.txt" in script
    for digest in M.STACK13_PINS.values():
        assert digest in script
    a.deck = "full"
    assert M.DECK in M.build_script(a, [], paths)
    a.pg_overlays = "pg.json"
    with pytest.raises(SystemExit):
        M.validate_run_args(a, [])
    for name in M.STACK13_PINS:
        f = tmp_path / name
        data = f.read_bytes()
        f.unlink()
        with pytest.raises(ValueError):
            M.verify_stack13(tmp_path)
        f.write_bytes(b"wrong")
        with pytest.raises(ValueError):
            M.verify_stack13(tmp_path)
        f.write_bytes(data)


def test_report_only(tmp_path):
    M.stage_stack(tmp_path)
    (tmp_path / "run_meta.json").write_text(json.dumps(dict(deck="stack13-full")))
    cells = tmp_path / "parent_cells.json"
    cells.write_text(json.dumps(dict(empty_allowed=["sram"])))
    v = M._bind(dict(verdict="PASS"), tmp_path)
    assert v["report_only"] and v["unchecked_parent"] == ["sram"]
    assert M._bind(dict(verdict="FAIL"), tmp_path)["verdict"] == "FAIL"
    cells.write_text(json.dumps(dict(pg_overlays=["unexpected"])))
    with pytest.raises(ValueError):
        M._bind(dict(verdict="PASS"), tmp_path)


@pytest.mark.parametrize("empty,expected", [([], "REPORT-ONLY"), (["required_logic"], "UNVERIFIABLE")])
def test_rejudge_preserves_nested_logic_gap(tmp_path, empty, expected):
    M.stage_stack(tmp_path)
    cells = dict(hard_core_insts=[dict(master="C", bbox=[0, 0, 10, 10])],
                 dbu=.00025, nested_cells_empty=dict(C=empty))
    (tmp_path / "parent_cells.json").write_text(json.dumps(cells))
    (tmp_path / "run_meta.json").write_text(json.dumps(dict(deck="stack13-full")))
    (tmp_path / "run_complete").touch()
    win = tmp_path / "win"
    win.mkdir()
    for kind in ("merged", "parent_only", "macros_only"):
        (win / (kind + "_windows.json")).write_text(json.dumps([dict(i=0, master="C", bbox=[-5, -5, 15, 15])]))
        (win / (kind + "_0.lyrdb")).write_text("<report-database><items></items></report-database>")
    (win / "shorts_0.json").write_text("{}")
    assert M.verdict(args(tmp_path)) == 1
    assert json.loads((tmp_path / "verdict.json").read_text())["verdict"] == expected


def test_manifest_error_verdict(tmp_path):
    a = args(tmp_path)
    a.parent_def = str(tmp_path / "p.def")
    Path(a.parent_def).touch()
    a.core = []
    a.pg_overlays = str(tmp_path / "missing")
    assert M.run(a) == 2
    assert json.loads((tmp_path / "verdict.json").read_text())["verdict"] == "ERROR"


def setup_manifest(tmp_path):
    pg = tmp_path / "pg.gds"
    pg.write_bytes(b"stale")
    return dict(path="pg.gds", top="PG", sha256=M.sha256_file(pg))


@pytest.mark.parametrize("change", ["duplicate", "sha256", "path", "empty", "top", "extra"])
def test_manifest_rejection(tmp_path, change):
    row = setup_manifest(tmp_path)
    rows = [row]
    if change == "duplicate":
        rows.append(row)
    elif change == "empty":
        rows.clear()
    else:
        row[change] = {"path": "../other.gds", "sha256": "0"*64}.get(change, "")
    path = tmp_path / "manifest.json"
    path.write_text(json.dumps(rows))
    with pytest.raises(ValueError):
        M.stage_pg(path, tmp_path)


def layout(db, name):
    ly = db.Layout()
    ly.dbu = .00025
    return ly, ly.create_cell(name)


@pytest.mark.parametrize("mutation", [None, "top", "dbu", "collision", "empty", "staged", "meta", "M14", "V13", "nested", "text", "boundary", "purpose"])
def test_insert_and_baselines(tmp_path, mutation):
    db = pytest.importorskip("pya")
    parent, top = layout(db, "P")
    top.insert(db.CellInstArray(parent.create_cell("core").cell_index(), db.Trans()))
    if mutation == "collision":
        parent.create_cell("PG")
    for name in ("core", "PG"):
        ly, t = layout(db, name)
        kind = mutation if name == "PG" else None
        if kind == "text":
            t.shapes(ly.layer(110, 0)).insert(db.Text("text", db.Trans()))
        elif kind != "empty":
            layer = {"M14": 150, "V13": 145, "boundary": 100}.get(kind, 110)
            t.shapes(ly.layer(layer, int(kind == "purpose"))).insert(db.Box(0, 0, 100, 100))
        if kind == "nested":
            child = ly.create_cell("unsupported")
            child.shapes(ly.layer(150, 0)).insert(db.Box(0, 0, 100, 100))
            t.insert(db.CellInstArray(child.cell_index(), db.Trans()))
        if name == "PG" and mutation == "dbu":
            ly.dbu = .001
        ly.write(str(tmp_path / (name + ".gds")))
    path = tmp_path / "manifest.json"
    path.write_text(json.dumps([dict(path="PG.gds", top="BAD" if mutation == "top" else "PG",
                                     sha256=M.sha256_file(tmp_path / "PG.gds"))]))
    meta = tmp_path / "run_meta.json"
    meta.write_text(json.dumps(M.stage_pg(path, tmp_path)))
    if mutation == "staged":
        (tmp_path / "overlay_0000.gds").write_bytes(b"bad")
    cmap = tmp_path / "macro_map.json"
    cmap.write_text(json.dumps(dict(core=str(tmp_path / "core.gds"))))
    env = dict(mode="parent", pg_sha="wrong" if mutation == "meta" else M.sha256_file(meta),
               out_dir=str(tmp_path), macro_map=str(cmap), design_name="P", gds_files="")
    # Exercise the entire PYA parent branch on an in-memory imported DEF.
    script = M.PYA.read_text().replace("read_def(in_def, tech_file)", "parent")
    env["parent"] = parent
    if mutation:
        with pytest.raises(RuntimeError, match="PG"):
            exec(script, env)
        return
    exec(script, env)
    for name, present in (("merged", True), ("parent_only", True), ("macros_only", False)):
        ly = db.Layout()
        ly.read(str(tmp_path / (name + ".gds")))
        pg = [i for i in ly.top_cell().each_inst() if i.cell.name == "PG"]
        assert len(pg) == int(present)
        if present:
            assert pg[0].trans == db.Trans() and pg[0].bbox() == db.Box(0, 0, 100, 100)


@pytest.mark.skipif(not shutil.which("klayout"), reason="requires KLayout CLI")
def test_real_upper_width_markers(tmp_path):
    version = subprocess.check_output(["klayout", "-b", "-v"], text=True, stderr=subprocess.STDOUT)
    if "KLayout 0.26." in version:
        pytest.skip("KLayout 0.26 crashes loading this deck, use the ORFS KLayout executable")
    db = pytest.importorskip("pya")
    M.stage_stack(tmp_path)
    M.verify_stack13(tmp_path)
    for width in (100, 2000):
        ly, top = layout(db, "probe")
        for layer in (110, 120, 130, 140):
            top.shapes(ly.layer(layer, 0)).insert(db.Box(0, 0, width, 8000))
        ly.write(str(tmp_path / "probe.gds"))
        report = tmp_path / f"{width}.lyrdb"
        subprocess.run(["klayout", "-b", "-r", "stack.lydrc", "-rd", "in_gds=probe.gds", "-rd",
                        f"report_file={report}"], check=True, cwd=tmp_path)
        seen = {name for name, _ in M.parse_lyrdb(report, ly.dbu)}
        expected = {f"M{n}.W.1" for n in range(10, 14)}
        assert (expected <= seen if width == 100 else not seen)


def test_only_stack13_full_isolates_core_and_parent(tmp_path):
    M.stage_stack(tmp_path)
    paths = dict(out="/out", lefs="/lef", tool="/tool", pdef="/parent", core0="/core")
    for mode in ("stack13-full", "beol", "full"):
        a = args(tmp_path)
        a.deck = mode
        script = M.build_script(a, [("A", "a.def")], paths)
        if mode == "stack13-full":
            assert M.check_declared_macros("/out/core_A.log") in script
            assert M.check_declared_macros("/out/parent.log") in script
            assert script.index("explicit_lefs=1") < script.index("$K -rd mode=core") < script.index("$K -rd mode=parent")
        else:
            assert "explicit_lefs" not in script and "creating dummy macro" not in script


def test_def_ignores_duplicate_sibling_only_in_isolated_mode(tmp_path):
    pytest.importorskip("pya")
    M.stage_stack(tmp_path)
    lef = tmp_path / "configured.lef"
    lef.write_text("""VERSION 5.8 ;
MACRO EXPLICIT
  CLASS BLOCK ;
  SIZE 1 BY 1 ;
END EXPLICIT
END LIBRARY
""")
    # The extra sibling reproduces the duplicate macro error seen during HEAD assembly.
    sibling = tmp_path / "def"
    sibling.mkdir()
    shutil.copyfile(lef, sibling / "unexpected.lef")
    design = sibling / "top.def"
    design.write_text("""VERSION 5.8 ;
DESIGN TOP ;
UNITS DISTANCE MICRONS 1000 ;
DIEAREA ( 0 0 ) ( 10000 10000 ) ;
COMPONENTS 1 ;
- inst EXPLICIT + FIXED ( 2000 2000 ) N ;
END COMPONENTS
END DESIGN
""")
    template = tmp_path / "stack.lyt"
    template.write_text(template.read_text().replace("./platforms/asap7/lef/asap7_tech_1x_201209.lef", str(lef)))
    env = {}
    exec(M.PYA.read_text().split('if mode == "core":')[0], env)
    with pytest.raises(RuntimeError, match="Duplicate MACRO"):
        env["read_def"](str(design), str(template))
    env["explicit_lefs"] = "1"
    ly = env["read_def"](str(design), str(template))
    assert [inst.cell.name for inst in ly.cell("TOP").each_inst()] == ["EXPLICIT"]
    assert ly.cell("EXPLICIT").dbbox().width() == 1


def test_missing_declared_lef_warning_fails_closed(tmp_path):
    log = tmp_path / "DEF import.log"
    def status():
        return subprocess.run(["bash", "-ec", M.check_declared_macros(str(log))]).returncode
    assert status() == 6
    log.write_text("Warning: Macro not found in LEF file: EXTRA - creating dummy macro\n")
    assert status() == 6
    log.write_text("Warning: DEF UNITS does not match reader DBU\n")
    assert status() == 0


@pytest.mark.parametrize("mode", ["parent", "core"])
def test_missing_mirrored_macro_cannot_be_hidden_by_gds(tmp_path, mode):
    db = pytest.importorskip("pya")
    M.stage_stack(tmp_path)
    declared = tmp_path / "declared.lef"
    declared.write_text("VERSION 5.8 ;\nMACRO GOOD\n CLASS BLOCK ;\n SIZE 1 BY 2 ;\nEND GOOD\nEND LIBRARY\n")
    template = tmp_path / "stack.lyt"
    template.write_text(template.read_text().replace("./platforms/asap7/lef/asap7_tech_1x_201209.lef", str(declared)))
    sibling = tmp_path / "adjacent"
    sibling.mkdir()
    (sibling / "extra.lef").write_text(declared.read_text().replace("GOOD", "EXTRA"))
    design = sibling / "top.def"
    design.write_text("""VERSION 5.8 ;
DESIGN TOP ;
UNITS DISTANCE MICRONS 1000 ;
DIEAREA ( 0 0 ) ( 20000 20000 ) ;
COMPONENTS 1 ;
- inst EXTRA + FIXED ( 5000 5000 ) FS ;
END COMPONENTS
END DESIGN
""")
    ly, top = layout(db, "EXTRA")
    top.shapes(ly.layer(40, 0)).insert(db.Box(0, 0, 4000, 8000))
    gds = tmp_path / "extra.gds"
    ly.write(str(gds))
    cmap = tmp_path / "map.json"
    cmap.write_text(json.dumps(dict(EXTRA=str(gds))))
    env = dict(mode=mode, explicit_lefs="1", in_def=str(design), tech_file=str(template),
               design_name="TOP", macro_map=str(cmap), gds_files=str(gds) if mode == "core" else "",
               out_dir=str(tmp_path), master="TOP", out_file=str(tmp_path / "core.gds"))
    with pytest.raises(RuntimeError, match="missing LEF geometry.*EXTRA"):
        exec(M.PYA.read_text(), dict(env))
    declared.write_text(declared.read_text().replace("GOOD", "EXTRA"))
    exec(M.PYA.read_text(), dict(env))
    result = db.Layout()
    result.read(str(tmp_path / ("merged.gds" if mode == "parent" else "core.gds")))
    assert [i.dbbox() for i in result.top_cell().each_inst()] == [db.DBox(5, 5, 6, 7)]
