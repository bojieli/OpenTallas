"""core_module_receipt.py / su_lane_core_receipt.py / qc_su_sync_rst.py: module-level RTL receipt of the su_lane cores.
Needs verilator 5 (json tree) and yosys (formal); skipped where they are missing."""
import hashlib
import json
import os
import re
import shutil
import sys
import tempfile
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
sys.path.insert(0, str(HERE))
import core_module_receipt as C  # noqa: E402
import qc_su_sync_rst as G  # noqa: E402
import su_lane_core_receipt as L  # noqa: E402

need = pytest.mark.skipif(not (os.access(C.VERILATOR, os.X_OK) and os.access(C.YOSYS, os.X_OK)), reason="needs verilator 5 + yosys 0.68")

LEAF = """module leaf #(parameter integer N = 2) (input wire clk, input wire d, output wire q);
    reg [N-1:0] s;
    always @(posedge clk) s <= {s[N-2:0], d};
    assign q = s[N-1];
endmodule
"""
LAND_OLD = """module land (input wire ck, input wire rst_n, output wire rst);
    reg rs1, rs2;
    always @(posedge ck or negedge rst_n)
        if (!rst_n) begin rs1 <= 1'b0; rs2 <= 1'b0; end
        else begin rs1 <= 1'b1; rs2 <= rs1; end
    assign rst = rs2;
endmodule
"""
LAND_NEW = LAND_OLD.replace("module land", "module core_land").replace("posedge ck or negedge rst_n", "posedge ck")
TOP = """module top (input wire clk, input wire rst_n, input wire d, output wire q);
    wire r;
    {land} u_l (.ck(clk), .rst_n(rst_n), .rst(r));
    leaf #(.N({n})) u_a (.clk(clk), .d(d & r), .q(q));
endmodule
"""


def side(tmp, name, land_src, land, n=2, extra=""):
    d = tmp / name
    d.mkdir()
    (d / "a.sv").write_text(LEAF + TOP.format(land=land, n=n) + extra)
    (d / "b.sv").write_text(land_src)
    (d / "files.txt").write_text("a.sv\nb.sv\n")
    return d


def run(tmp, kit, die, name_map, out="r.json", **kw):
    m = tmp / "map.json"
    m.write_text(json.dumps(dict(name_map=name_map)))
    args = ["--top", "top", "--kit-files", str(kit / "files.txt"), "--die-files", str(die / "files.txt"), "--kit-root", str(kit),
            "--die-root", str(die), "--map", str(m), "--out", str(tmp / out)]
    rc = C.main(args + kw.get("extra", []))
    return rc, json.loads((tmp / out).read_text())


@need
def test_renamed_landing_passes_with_the_declared_map(tmp_path):
    kit = side(tmp_path, "kit", LAND_NEW.replace("core_land", "land"), "land")
    die = side(tmp_path, "die", LAND_NEW, "core_land")
    rc, r = run(tmp_path, kit, die, {"land": "core_land"})
    assert rc == 0 and r["verdict"] == "PASS" and r["name_map"] == {"land": "core_land"}
    assert {m["status"] for m in r["modules"]} == {"OK"}


@need
def test_undeclared_rename_is_missing_plus_added(tmp_path):
    kit = side(tmp_path, "kit", LAND_NEW.replace("core_land", "land"), "land")
    die = side(tmp_path, "die", LAND_NEW, "core_land")
    rc, r = run(tmp_path, kit, die, {})
    assert rc == 1 and {m["status"] for m in r["modules"]} >= {"MISSING", "ADDED"}


@need
def test_added_unprefixed_shared_module_refuses(tmp_path):
    kit = side(tmp_path, "kit", LAND_NEW.replace("core_land", "land"), "land")
    extra = "module wrap (input wire clk, input wire d, output wire q);\n    land u_x (.ck(clk), .rst_n(d), .rst(q));\nendmodule\n"
    die = side(tmp_path, "die", LAND_NEW.replace("core_land", "land"), "land")
    (die / "a.sv").write_text((die / "a.sv").read_text().replace("leaf #(.N(2)) u_a (.clk(clk), .d(d & r), .q(q));",
                                                                  "leaf #(.N(2)) u_a (.clk(clk), .d(d & r), .q(q));\n    wire z; wrap u_w (.clk(clk), .d(d), .q(z));") + extra)
    rc, r = run(tmp_path, kit, die, {})
    assert rc == 1 and any(x.startswith("ADDED: die module wrap") for x in r["refusals"])


@need
def test_missing_module_refuses(tmp_path):
    kit = side(tmp_path, "kit", LAND_NEW.replace("core_land", "land"), "land")
    die = side(tmp_path, "die", LAND_NEW.replace("core_land", "land"), "land")
    (die / "a.sv").write_text((die / "a.sv").read_text().replace("leaf #(.N(2)) u_a (.clk(clk), .d(d & r), .q(q));", "assign q = d & r;"))
    rc, r = run(tmp_path, kit, die, {})
    assert rc == 1 and any(x.startswith("MISSING: kit module leaf") for x in r["refusals"])


@need
@pytest.mark.parametrize("nm,why", [({"land": "x", "leaf": "x"}, "two kit names"), ({"nope": "x"}, "not a module of the kit"),
                                    ({"land": "leaf"}, "also an un-mapped module"), ({"la*": "x"}, "no wildcard")])
def test_ambiguous_or_wild_map_refuses(tmp_path, nm, why):
    kit = side(tmp_path, "kit", LAND_NEW.replace("core_land", "land"), "land")
    rc, r = run(tmp_path, kit, kit, nm)
    assert rc == 1 and any(why in x for x in r["refusals"]), r["refusals"]


@need
def test_swapped_map_entry_is_red(tmp_path):
    kit = side(tmp_path, "kit", LAND_NEW.replace("core_land", "land"), "land")
    die = side(tmp_path, "die", LAND_NEW, "core_land")
    good, _ = run(tmp_path, kit, die, {"land": "core_land"})
    swapped, r = run(tmp_path, kit, die, {"land": "leaf", "leaf": "core_land"})
    assert good == 0 and swapped == 1


@need
def test_changed_parameter_is_red(tmp_path):
    kit = side(tmp_path, "kit", LAND_NEW.replace("core_land", "land"), "land", n=2)
    die = side(tmp_path, "die", LAND_NEW, "core_land", n=3)
    rc, r = run(tmp_path, kit, die, {"land": "core_land"})
    assert rc == 1 and any("leaf" in x for x in r["refusals"])


@need
def test_changed_synchroniser_depth_is_red_in_text_and_formal(tmp_path):
    deep = LAND_NEW.replace("reg rs1, rs2;", "reg rs1, rs2, rs3;").replace("rs2 <= 1'b0; end", "rs2 <= 1'b0; rs3 <= 1'b0; end").replace(
        "rs2 <= rs1; end", "rs2 <= rs1; rs3 <= rs2; end").replace("assign rst = rs2", "assign rst = rs3")
    kit = side(tmp_path, "kit", LAND_NEW.replace("core_land", "land"), "land")
    die = side(tmp_path, "die", deep, "core_land")
    (tmp_path / "old.v").write_text(LAND_OLD)
    (tmp_path / "new.v").write_text(LAND_NEW)
    (tmp_path / "deep.v").write_text(deep)
    rc, r = run(tmp_path, kit, die, {"land": "core_land"},
                extra=["--prove-landing", f"{tmp_path/'old.v'}:land:{tmp_path/'deep.v'}:core_land"])
    assert rc == 1 and any(x.startswith("TEXT-DIFF") or x.startswith("DIFF") for x in r["refusals"]) and any(x.startswith("FORMAL") for x in r["refusals"])


@need
def test_formal_async_old_form_against_sync_new_form(tmp_path):
    (tmp_path / "old.v").write_text(LAND_OLD)
    (tmp_path / "new.v").write_text(LAND_NEW)
    relaxed = C.prove_landing(tmp_path / "old.v", "land", tmp_path / "new.v", "core_land", C.YOSYS, str(tmp_path))
    strict = C.prove_landing(tmp_path / "old.v", "land", tmp_path / "new.v", "core_land", C.YOSYS, str(tmp_path), strict=True)
    assert relaxed["equal"] is True      # same release cycle, assertion one clock later at most
    assert strict["equal"] is False      # the asynchronous form asserts in the same cycle: the claim is not 'identical'
    same = C.prove_landing(tmp_path / "new.v", "core_land", tmp_path / "new.v", "core_land", C.YOSYS, str(tmp_path), strict=True)
    assert same["equal"] is True


@need
@pytest.mark.parametrize("edit", [("if (!rst_n)", "if (rst_n)"), ("rs2 <= rs1; end", "rs2 <= 1'b1; end"),
                                  ("assign rst = rs2", "assign rst = rs1")])
def test_formal_mutants_of_the_new_form_are_red(tmp_path, edit):
    # the clock edge sense is not modelled by sat -seq (one step = one edge): a negedge mutant is caught by the TEXT comparison only
    (tmp_path / "old.v").write_text(LAND_OLD)
    bad = LAND_NEW.replace(*edit)
    assert bad != LAND_NEW
    (tmp_path / "bad.v").write_text(bad)
    assert C.prove_landing(tmp_path / "old.v", "land", tmp_path / "bad.v", "core_land", C.YOSYS, str(tmp_path))["equal"] is False


# ---- the real cores --------------------------------------------------------------------------------------------

def test_generated_core_file_is_what_the_shared_source_gives():
    assert G.main(["--check", "--repo", str(REPO)]) == 0


def test_generated_core_file_check_is_red_when_stale(tmp_path):
    for f in (G.LEAVES, G.OUT):
        (tmp_path / f).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(REPO / f, tmp_path / f)
    p = tmp_path / G.OUT
    p.write_text(p.read_text().replace("assign rst = rs2;", "assign rst = rs1;"))
    assert G.main(["--check", "--repo", str(tmp_path)]) == 1


def test_every_su_lane_cut_file_instantiates_the_core_specific_leaf_and_none_the_shared_one():
    files = sorted((REPO / "rtl/physical").glob("qfd_qc_su_lane_w_*.sv"))     # west only: no east core is built, bound QC top 5fcb4ec5 has none
    assert len(files) == 16
    for f in files:
        t = f.read_text()
        assert len(re.findall(r"(?m)^    ot_qc_su_qfd_dv_s5_lrly u_u_lrly\d", t)) == 1, f.name
        assert not re.search(r"(?m)^    qfd_dv_s5_lrly ", t), f.name


def test_east_cut_files_are_left_alone():
    for f in (REPO / "rtl/physical").glob("qfd_qc_su_lane_e_*.sv"):
        assert "ot_qc_su_qfd_dv_s5_lrly" not in f.read_text(), f.name


def test_new_kits_are_unpatched_and_the_counted_patches_are_kept_for_the_receipt():
    sys.path.insert(0, str(REPO / "physical/die_plan/qwen_compute/cores"))
    import qc_core_wave as W
    assert W.SU_LANE_PATCHES == [] and len(W.SU_LANE_COUNTED_PATCHES) == 2
    assert W.SU_LANE_SOURCES == W.SU_LANE_COUNTED_SOURCES + ["rtl/physical/ot_qc_su_qfd_dv_s5_lrly.sv"]


@need
@pytest.mark.parametrize("lane", ["w_l0", "w_l7"])
def test_counted_su_lane_core_matches_the_die_rtl_module_by_module(tmp_path, lane):
    assert L.receipt(REPO, lane, tmp_path) == 0
    r = json.loads((tmp_path / f"{lane}.receipt.json").read_text())
    assert r["kit_source"] == "rebuilt" and r["counting_evidence"] is False      # only --kit-root is counting evidence
    assert r["verdict"] == "PASS" and r["kit_modules"] == r["die_modules"] > 100
    assert r["name_map"] == L.NAME_MAP
    assert [f["equal"] for f in r["formal"]] == [True, True] and [f["strict"] for f in r["formal"]] == [False, True]
    names = {m["die"] for m in r["modules"]}
    # point 4 of the COORD decision: the head kit patch is dead text, proven by the elaborated hierarchy
    assert not any(n.startswith("qfd_dv_s1_rst_land") for n in names) and "qfd_dv_s5_rst2" not in names
    assert {"ot_qc_su_qfd_dv_s5_lrly", "ot_qc_su_qfd_dv_s5_rst2"} <= names


@need
def test_real_core_with_the_old_asynchronous_landing_is_refused(tmp_path):
    # the die RTL BEFORE this change (shared leaf, asynchronous landing) against the counted kit: the one live difference
    root = tmp_path / "die"
    W, _ = L.load_wave(REPO)
    files = L.lane_files(W.SU_LANE_COUNTED_SOURCES, "w_l0")
    for f in files:
        (root / f).parent.mkdir(parents=True, exist_ok=True)
        t = (REPO / f).read_text().replace("    ot_qc_su_qfd_dv_s5_lrly u_u_lrly", "    qfd_dv_s5_lrly u_u_lrly")
        (root / f).write_text(t)
    kit = tmp_path / "kit"
    L.build_counted_kit(REPO, "w_l0", kit)
    (tmp_path / "k.txt").write_text("\n".join(files))
    (tmp_path / "m.json").write_text(json.dumps(dict(name_map={})))
    rc = C.main(["--top", "qfd_qc_su_lane_w_l0", "--kit-files", str(tmp_path / "k.txt"), "--die-files", str(tmp_path / "k.txt"),
                 "--kit-root", str(kit), "--die-root", str(root), "--map", str(tmp_path / "m.json"), "--out", str(tmp_path / "o.json")])
    r = json.loads((tmp_path / "o.json").read_text())
    assert rc == 1 and any("qfd_dv_s5_rst2" in x for x in r["refusals"])


def _record(kit, files, module):
    """write the core_receipt.json a real kit carries (sha256 of each kit file, keyed by file name)"""
    (Path(kit) / "core_receipt.json").write_text(json.dumps(dict(module=module, rtl_files={
        Path(f).name: dict(kit_sha256=hashlib.sha256((Path(kit) / f).read_bytes()).hexdigest()) for f in files})))


@need
@pytest.mark.parametrize("mutant", ["swap_map", "parameter", "depth", "lane_unprefixed"])
def test_real_core_mutants_are_red(tmp_path, mutant, monkeypatch):
    lane = "w_l0"
    repo = tmp_path / "repo"
    W, _ = L.load_wave(REPO)
    for f in set(L.lane_files(W.SU_LANE_SOURCES, lane)) | {G.LEAVES}:
        (repo / f).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(REPO / f, repo / f)
    for sub in ("physical/die_plan/qwen_compute/cores",):
        shutil.copytree(REPO / sub, repo / sub, ignore=shutil.ignore_patterns("a0*", "su", "__pycache__", "legacy"))
    shutil.copytree(REPO / "physical/die_plan/qwen_compute/cores/legacy", repo / "physical/die_plan/qwen_compute/cores/legacy", dirs_exist_ok=True,
                    ignore=shutil.ignore_patterns("__pycache__"))
    lane_f = repo / f"rtl/physical/qfd_qc_su_lane_{lane}.sv"
    sync_f = repo / "rtl/physical/ot_qc_su_qfd_dv_s5_lrly.sv"
    if mutant == "parameter":
        lane_f.write_text(lane_f.read_text().replace(".MEMORY_READ_EXTRA(9)", ".MEMORY_READ_EXTRA(8)"))
    elif mutant == "depth":
        t = sync_f.read_text()
        sync_f.write_text(t.replace("reg rs1, rs2;", "reg rs1, rs2, rs3;", 1).replace("rs2 <= 1'b0; end", "rs2 <= 1'b0; rs3 <= 1'b0; end", 1)
                          .replace("rs2 <= rs1; end", "rs2 <= rs1; rs3 <= rs2; end", 1).replace("assign rst = rs2;", "assign rst = rs3;", 1))
    elif mutant == "lane_unprefixed":      # a shared un-prefixed leaf is back in the hierarchy next to the core-specific one
        lane_f.write_text(lane_f.read_text().replace("    ot_qc_su_qfd_dv_s5_lrly u_u_lrly0", "    qfd_dv_s5_lrly u_u_lrly0"))
    if mutant == "swap_map":
        monkeypatch.setattr(L, "NAME_MAP", {"qfd_dv_s5_lrly": "ot_qc_su_qfd_dv_s5_rst2", "qfd_dv_s5_rst2": "ot_qc_su_qfd_dv_s5_lrly"})
    # the counted kit is built from the unmutated repo files (the counted RTL does not change with a mutant die)
    kit = tmp_path / "kit"
    _record(kit, L.build_counted_kit(REPO, lane, kit), f"qfd_qc_su_lane_{lane}")
    assert L.receipt(repo, lane, tmp_path / "out", kit_root=kit) == 1


@need
def test_kit_root_without_the_kit_record_is_its_own_verdict_and_rc_2(tmp_path):
    kit = tmp_path / "kit"
    L.build_counted_kit(REPO, "w_l0", kit)          # a rebuilt tree has no core_receipt.json
    assert L.receipt(REPO, "w_l0", tmp_path / "o", kit_root=kit) == 2
    r = json.loads((tmp_path / "o" / "w_l0.receipt.json").read_text())
    assert r["verdict"] == "NO-KIT-RECORD" and r["counting_evidence"] is False and r["kit_source"] == "kit-root"


# ---- coll_fold cores -------------------------------------------------------------------------------------------
import coll_fold_core_receipt as CF  # noqa: E402


def test_fold_slice_default_is_the_old_asynchronous_leaf_and_every_list_resolves_the_new_leaf():
    t = (REPO / "rtl/rom/ot_coll_fold_slice.sv").read_text()
    assert "parameter integer SYNC_RST = 0" in t and "ot_coll_rst_leaf u_rs" in t
    # the new leaf lives in the file every list that names the fold slice's leaf already carries
    assert "module ot_qc_coll_rst_leaf" in (REPO / "rtl/rom/ot_coll_rst_leaf.sv").read_text()
    assert "module ot_coll_rst_leaf" in (REPO / "rtl/rom/ot_coll_rst_leaf.sv").read_text()


def test_new_fold_kits_are_unpatched_and_the_counted_patch_is_kept():
    sys.path.insert(0, str(REPO / "physical/die_plan/qwen_compute/cores"))
    import qc_core_wave as W
    assert W.COLL_FOLD_PATCHES == [] and len(W.COLL_FOLD_COUNTED_PATCHES) == 1
    assert W.COLL_FOLD_SOURCES == W.COLL_FOLD_COUNTED_SOURCES and W.COLL_FOLD_PARAMS == {"SYNC_RST": 1}


@need
def test_counted_coll_fold_core_matches_the_die_rtl_module_by_module(tmp_path):
    assert CF.receipt(REPO, tmp_path) == 0
    r = json.loads((tmp_path / "coll_fold.receipt.json").read_text())
    assert r["verdict"] == "PASS" and r["kit_modules"] == r["die_modules"] and r["name_map"] == CF.NAME_MAP
    assert [f["equal"] for f in r["formal"]] == [True, True] and [f["strict"] for f in r["formal"]] == [False, True]
    assert r["counting_evidence"] is False


def _fold_repo(tmp_path):
    repo = tmp_path / "repo"
    sys.path.insert(0, str(REPO / "physical/die_plan/qwen_compute/cores"))
    import qc_core_wave as W
    for f in set(W.COLL_FOLD_SOURCES) | set(W.COLL_FOLD_COUNTED_SOURCES) | {"rtl/rom/ot_coll_fold_slice.sv"}:
        (repo / f).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(REPO / f, repo / f)
    shutil.copytree(REPO / "physical/die_plan/qwen_compute/cores", repo / "physical/die_plan/qwen_compute/cores", ignore=shutil.ignore_patterns("a0*", "su", "__pycache__"))
    return repo


@need
@pytest.mark.parametrize("mutant", ["die_without_parameter", "parameter_zero", "generate_swapped", "depth", "polarity", "async_form"])
def test_coll_fold_mutants_are_red(tmp_path, mutant):
    repo = _fold_repo(tmp_path)
    kit = tmp_path / "kit"
    _record(kit, CF.build_counted_kit(REPO, kit), "ot_coll_fold_slice")          # the counted kit does not change with a mutant die
    leaf, fold = repo / CF.LEAF, repo / "rtl/rom/ot_coll_fold_slice.sv"
    wave = repo / "physical/die_plan/qwen_compute/cores/qc_core_wave.py"
    if mutant == "die_without_parameter":       # the die instance / kit spec forgets SYNC_RST: the asynchronous leaf is elaborated
        wave.write_text(wave.read_text().replace('COLL_FOLD_PARAMS = {"SYNC_RST": 1}', "COLL_FOLD_PARAMS = {}"))
    elif mutant == "parameter_zero":
        wave.write_text(wave.read_text().replace('COLL_FOLD_PARAMS = {"SYNC_RST": 1}', 'COLL_FOLD_PARAMS = {"SYNC_RST": 0}'))
    elif mutant == "generate_swapped":
        fold.write_text(fold.read_text().replace("if (SYNC_RST != 0) begin : g_rs_sync", "if (SYNC_RST == 0) begin : g_rs_sync"))
    elif mutant == "depth":
        leaf.write_text(leaf.read_text().replace("reg [1:0] s;   // QC", "reg [2:0] s;   // QC").replace("s <= {s[0], 1'b1};\n    assign q = s[1];\nendmodule\n", "s <= {s[1:0], 1'b1};\n    assign q = s[2];\nendmodule\n").replace("s <= 2'b00; else s <= {s[1:0]", "s <= 3'b000; else s <= {s[1:0]"))
    elif mutant == "polarity":
        leaf.write_text(leaf.read_text().replace("@(posedge clk) if (!arst_n)", "@(posedge clk) if (arst_n)"))
    else:
        leaf.write_text(leaf.read_text().replace("always @(posedge clk) if", "always @(posedge clk or negedge arst_n) if"))
    assert CF.receipt(repo, tmp_path / "o", kit_root=kit) == 1


@need
def test_coll_fold_receipt_refuses_a_text_edit_that_does_not_apply(tmp_path):
    repo = _fold_repo(tmp_path)
    fold = repo / "rtl/rom/ot_coll_fold_slice.sv"
    fold.write_text(fold.read_text().replace("ot_coll_rst_leaf u_rs (.clk(clk)", "ot_coll_rst_leaf u_rs (.clk(clk) "))
    assert CF.receipt(repo, tmp_path / "o") == 1


@need
def test_die_m_passes_sync_rst_to_the_fold_slices_default_unchanged():
    fl = ["rtl/rom/ot_rom_oneshot_die_m.sv", "rtl/rom/ot_coll_fold_slice.sv", "rtl/rom/ot_coll_rst_leaf.sv", "rtl/hdc/ot_hdc_prefix.sv", "rtl/hdc/ot_hdc_fastfp.sv",
          "rtl/hdc/ot_hdc_fp32_add_lat.sv", "rtl/lib/ot_hdly.sv", "rtl/rom/ot_coll_col_tile.sv",
          "physical/asap7_memory_macros/ot_sram_1r1w_32x128_m1/ot_sram_1r1w_32x128_m1.v", "physical/asap7_memory_macros/ot_sram_1r1w_32x546_m1/ot_sram_1r1w_32x546_m1.v"]
    P = ["N=4", "DEPTH=32", "IB=4", "FSL=1", "MEMM=1", "CT=1", "TXK=1", "PR=2", "IBH=1", "FPIPE=2"]
    def mods(extra):
        with tempfile.TemporaryDirectory() as t:
            return set(C.elaborate("ot_rom_oneshot_die_m", fl, [], [], C.VERILATOR, t, str(REPO), P + extra))
    d, s = mods([]), mods(["SYNC_RST=1"])
    assert "ot_coll_fold_slice" in d and "ot_qc_coll_rst_leaf" not in d      # default: old module names, async leaf (hardened master bound by name)
    assert "ot_qc_coll_rst_leaf" in s and "ot_coll_fold_slice" not in s       # SYNC_RST=1 reaches the u_fs instances


# ---- real (flat) kit copies + the core receipt the kit wrote ----------------------------------------------------


def _flat_kit(tmp_path, lane="w_l0"):
    """a kit dir like QC-STAGE/su_rehard/kits/<lane>/<lane>_<hash>: rtl/<name> flat + core_receipt.json with the kit shas"""
    tree = tmp_path / "tree"
    files = L.build_counted_kit(REPO, lane, tree)
    kit = tmp_path / "kit"
    (kit / "rtl").mkdir(parents=True)
    rec = {}
    for f in files:
        shutil.copy(tree / f, kit / "rtl" / Path(f).name)
        rec[Path(f).name] = dict(kit_sha256=hashlib.sha256((tree / f).read_bytes()).hexdigest())
    (kit / "core_receipt.json").write_text(json.dumps(dict(module=f"qfd_qc_su_lane_{lane}", rtl_files=rec)))
    return kit


@need
def test_flat_kit_with_its_core_receipt_is_counting_evidence(tmp_path):
    kit = _flat_kit(tmp_path)
    assert L.receipt(REPO, "w_l0", tmp_path / "o", kit_root=kit) == 0
    r = json.loads((tmp_path / "o/w_l0.receipt.json").read_text())
    assert r["counting_evidence"] is True and r["kit_record_check"]["refusals"] == [] and len(r["kit_record_check"]["rows"]) == 22
    assert [f["strict"] for f in r["formal"]] == [False, True] and all(f["equal"] for f in r["formal"])


@need
@pytest.mark.parametrize("mutant", ["file_changed", "file_unrecorded", "record_of_another_core", "record_lists_extra"])
def test_flat_kit_that_does_not_fit_its_core_receipt_is_refused(tmp_path, mutant):
    kit = _flat_kit(tmp_path)
    rp = kit / "core_receipt.json"
    rec = json.loads(rp.read_text())
    if mutant == "file_changed":      # a byte changed in a comment: the module text/tree stay, only the sha record can see it
        f = kit / "rtl/ot_hdc_delay.sv"
        f.write_text(f.read_text() + "\n// edited after the build\n")
    elif mutant == "file_unrecorded":
        del rec["rtl_files"]["ot_hdc_delay.sv"]
    elif mutant == "record_of_another_core":
        rec["module"] = "qfd_qc_su_lane_w_l1"
    else:
        rec["rtl_files"]["ghost.sv"] = dict(kit_sha256="0" * 64)
    rp.write_text(json.dumps(rec))
    assert L.receipt(REPO, "w_l0", tmp_path / "o", kit_root=kit) == 1
    r = json.loads((tmp_path / "o/w_l0.receipt.json").read_text())
    assert r["counting_evidence"] is False and any(x.startswith("KIT-RECORD") for x in r["refusals"])


@need
def test_extra_file_in_the_kit_rtl_dir_is_refused_not_counting(tmp_path):
    kit = _flat_kit(tmp_path)
    (kit / "rtl/extra_helper.sv").write_text("module extra_helper; endmodule\n")      # not in the list, not in the record
    assert L.receipt(REPO, "w_l0", tmp_path / "o", kit_root=kit) == 1
    r = json.loads((tmp_path / "o/w_l0.receipt.json").read_text())
    assert r["verdict"] == "REFUSE" and r["counting_evidence"] is False and any(x.startswith("KIT-EXTRA") for x in r["refusals"])


def _flat_fold_kit(tmp_path):
    tree = tmp_path / "tree"
    files = CF.build_counted_kit(REPO, tree)
    kit = tmp_path / "kit"
    (kit / "rtl").mkdir(parents=True)
    rec = {}
    for f in files:
        shutil.copy(tree / f, kit / "rtl" / Path(f).name)
        rec[Path(f).name] = dict(kit_sha256=hashlib.sha256((tree / f).read_bytes()).hexdigest())
    (kit / "core_receipt.json").write_text(json.dumps(dict(module="ot_coll_fold_slice", rtl_files=rec)))
    return kit


@need
def test_flat_fold_kit_with_its_core_receipt_is_counting_evidence(tmp_path):
    kit = _flat_fold_kit(tmp_path)
    assert CF.receipt(REPO, tmp_path / "o", kit_root=kit) == 0
    r = json.loads((tmp_path / "o/coll_fold.receipt.json").read_text())
    assert r["counting_evidence"] is True and r["kit_record_check"]["refusals"] == [] and r["die_params"] == ["SYNC_RST=1"]


@need
def test_fold_kit_without_record_or_with_extra_file(tmp_path):
    kit = _flat_fold_kit(tmp_path)
    (kit / "rtl/extra.sv").write_text("module extra; endmodule\n")
    assert CF.receipt(REPO, tmp_path / "o", kit_root=kit) == 1
    (kit / "rtl/extra.sv").unlink()
    (kit / "core_receipt.json").unlink()
    assert CF.receipt(REPO, tmp_path / "o2", kit_root=kit) == 2
