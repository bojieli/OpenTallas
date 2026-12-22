"""core_module_receipt.py / su_lane_core_receipt.py / qc_su_sync_rst.py: module-level RTL receipt of the su_lane cores.
Needs verilator 5 (json tree) and yosys (formal); skipped where they are missing."""
import json
import os
import re
import shutil
import sys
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
    L.build_counted_kit(REPO, lane, kit)
    assert L.receipt(repo, lane, tmp_path / "out", kit_root=kit) == 1


@need
def test_kit_root_receipt_is_counting_evidence(tmp_path):
    kit = tmp_path / "kit"
    L.build_counted_kit(REPO, "w_l0", kit)
    assert L.receipt(REPO, "w_l0", tmp_path / "o", kit_root=kit) == 0
    r = json.loads((tmp_path / "o" / "w_l0.receipt.json").read_text())
    assert r["kit_source"] == "kit-root" and r["counting_evidence"] is True


# ---- coll_fold cores -------------------------------------------------------------------------------------------
import coll_fold_core_receipt as CF  # noqa: E402


def test_shared_fold_slice_and_leaf_are_untouched_and_the_core_copy_is_generated():
    import qc_coll_fold_sync as FG
    t = (REPO / "rtl/rom/ot_coll_fold_slice.sv").read_text()
    assert "ot_coll_rst_leaf u_rs" in t and "ot_qc_coll_rst_leaf" not in t                # ~25 builds / benches / pinned lists name it
    assert "posedge clk or negedge arst_n" in (REPO / "rtl/rom/ot_coll_rst_leaf.sv").read_text()
    assert FG.main(["--check", "--repo", str(REPO)]) == 0


def test_core_copy_check_is_red_when_stale(tmp_path):
    import qc_coll_fold_sync as FG
    for f in (FG.FOLD, FG.OUT):
        (tmp_path / f).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(REPO / f, tmp_path / f)
    p = tmp_path / FG.OUT
    p.write_text(p.read_text().replace("s <= {s[0], 1'b1}", "s <= {s[0], 1'b0}"))
    assert FG.main(["--check", "--repo", str(tmp_path)]) == 1


def test_new_fold_kits_are_unpatched_and_the_counted_patch_is_kept():
    sys.path.insert(0, str(REPO / "physical/die_plan/qwen_compute/cores"))
    import qc_core_wave as W
    assert W.COLL_FOLD_PATCHES == [] and len(W.COLL_FOLD_COUNTED_PATCHES) == 1
    assert W.COLL_FOLD_SOURCES[0] == "rtl/physical/ot_qc_coll_fold_slice.sv" and not {"rtl/rom/ot_coll_rst_leaf.sv", "rtl/rom/ot_coll_fold_slice.sv"} & set(W.COLL_FOLD_SOURCES)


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
@pytest.mark.parametrize("mutant", ["shared_leaf_back", "depth", "polarity", "async_form"])
def test_coll_fold_mutants_are_red(tmp_path, mutant):
    repo = _fold_repo(tmp_path)
    kit = tmp_path / "kit"
    CF.build_counted_kit(REPO, kit)          # the counted kit does not change with a mutant die
    leaf = repo / CF.NEW
    if mutant == "shared_leaf_back":
        leaf.write_text(leaf.read_text().replace("ot_qc_coll_rst_leaf u_rs", "ot_coll_rst_leaf u_rs"))
        shutil.copy(REPO / "rtl/rom/ot_coll_rst_leaf.sv", repo / "rtl/rom/ot_coll_rst_leaf.sv")
    elif mutant == "depth":
        leaf.write_text(leaf.read_text().replace("reg [1:0] s;", "reg [2:0] s;").replace("{s[0], 1'b1}", "{s[1:0], 1'b1}").replace("s <= 2'b00", "s <= 3'b000").replace("assign q = s[1]", "assign q = s[2]"))
    elif mutant == "polarity":
        leaf.write_text(leaf.read_text().replace("if (!arst_n)", "if (arst_n)"))
    else:
        leaf.write_text(leaf.read_text().replace("posedge clk)", "posedge clk or negedge arst_n)"))
    assert CF.receipt(repo, tmp_path / "o", kit_root=kit) == 1


@need
def test_coll_fold_die_before_this_change_is_refused(tmp_path):
    repo = _fold_repo(tmp_path)
    W, _ = CF.SL.load_wave(REPO)
    kit = tmp_path / "kit"
    CF.build_counted_kit(REPO, kit)
    (tmp_path / "f.txt").write_text("\n".join(W.COLL_FOLD_COUNTED_SOURCES))
    for f in W.COLL_FOLD_COUNTED_SOURCES:
        (repo / f).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(REPO / f, repo / f)       # the die side before this change = the shared sources
    (tmp_path / "m.json").write_text(json.dumps(dict(name_map={})))
    rc = C.main(["--top", "ot_coll_fold_slice", "--kit-files", str(tmp_path / "f.txt"), "--die-files", str(tmp_path / "f.txt"), "--kit-root", str(kit),
                 "--die-root", str(repo), "--map", str(tmp_path / "m.json"), "--out", str(tmp_path / "o.json")])
    r = json.loads((tmp_path / "o.json").read_text())
    assert rc == 1 and any("ot_coll_rst_leaf" in x for x in r["refusals"])
