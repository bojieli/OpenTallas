import hashlib
import json
from pathlib import Path
import sys

root = Path.cwd()
sys.path.insert(0, str(root / "tool-b80"))
import merged_gds_drc as mdr

def load(path):
    return json.loads(path.read_text())

def sha(path):
    with path.open("rb") as source:
        return hashlib.file_digest(source, "sha256").hexdigest()

def save(path, value):
    path.write_text(json.dumps(value, indent=2) + "\n")

old = root / "old"
new = root / "new"
out = root / "out"
node = "ot_qwen_tile_node"
previous = load(old / "verdict.json")
rerun = load(new / "run_meta.json")
cells = load(new / "parent_cells.json")
old_cells = load(old / "parent_cells.json")
windows = load(old / "merged_windows.json")
layout_receipt = load(new / "early-source.json")
assert previous["verdict"] == "PASS"
assert all(previous[k] == 0 for k in ("new_hardcore", "new_parent", "new_unchecked"))
assert previous["deck_sha256"] == sha(new / "beol.lydrc")
for k in ("parent_def_sha256", "halo_um", "deck"):
    assert previous[k] == rerun[k], (k, previous[k], rerun[k])
assert previous["allow_empty"] == "^(ot_rom_4096x266_m8)$"
assert rerun["allow_empty"] == "^ot_rom_4096x266_m8$"
assert sha(old / "merged_gds_drc_pya.py") == sha(root / "tool-b80" / "merged_gds_drc_pya.py")
assert cells["hard_core_insts"] == old_cells["hard_core_insts"]
assert cells["nested_cells_empty"] == old_cells["nested_cells_empty"] == {
    "ot_qwen_tile_romleaf": ["ot_rom_4096x266_m8"],
}
assert cells["missing"] == cells["empty_allowed"] == []
assert len(windows) == len(cells["hard_core_insts"]) == 19
unchanged = {}
for master in ("ot_qwen_tile_lsl_rawfault_m3", "ot_qwen_tile_romleaf"):
    unchanged[master] = sha(new / f"core_{master}.def")
    assert unchanged[master] == previous["core_sha256"][master]
assert sha(new / "merged.gds") == layout_receipt["gds_sha256"]
index, = [i for i, r in enumerate(cells["hard_core_insts"]) if r["master"] == node]
placement = cells["hard_core_insts"][index]["bbox"]
for bbox in load(out / "node_actual_bbox.json").values():
    assert bbox[0] >= -0.01 and bbox[1] >= -0.01
    assert bbox[2] <= (placement[2] - placement[0]) + 0.01
    assert bbox[3] <= (placement[3] - placement[1]) + 0.01
support = [placement[0] - 0.01, placement[1] - 0.01, placement[2] + 0.01, placement[3] + 0.01]
touched = [w["i"] for w in windows if
           support[0] < w["bbox"][2] and support[2] > w["bbox"][0] and
           support[1] < w["bbox"][3] and support[3] > w["bbox"][1]]
assert touched == [index], touched
if sys.argv[1] == "prepare":
    clip_cells = dict(cells, hard_core_insts=[cells["hard_core_insts"][index]])
    save(out / "node_cells.json", clip_cells)
else:
    expected = dict(windows[index], i=0)
    for variant in ("merged", "parent_only", "macros_only"):
        assert load(out / "win" / f"{variant}_windows.json") == [expected]
    scoped = mdr.window_compare(out, load(out / "node_cells.json"), rerun["halo_um"])
    summary = mdr.judge(scoped, cells, None)
    summary.update(node_window_in_previous_deck=index, recomputed_windows=1,
                   prior_pass_windows_disjoint_from_node=18,
                   inherited_parent_def_sha256=rerun["parent_def_sha256"],
                   unchanged_child_def_sha256=unchanged, gds_sha256=layout_receipt["gds_sha256"],
                   deck_sha256=previous["deck_sha256"], node_odb_sha256=rerun["core_db_sha256"][node],
                   original_tool_sha256=previous["tool_sha256"], current_tool_sha256=rerun["tool_sha256"],
                   original_pya_sha256=sha(old/"merged_gds_drc_pya.py"),
                   current_pya_sha256=sha(root/"tool-b80/merged_gds_drc_pya.py"),
                   raw_deck_results={v:sha(out/"win"/f"{v}_0.lyrdb") for v in
                                     ("merged", "parent_only", "macros_only")})
    save(out / "incremental_result.json", summary)
    print(json.dumps(summary, indent=2), flush=True)
    raise SystemExit(summary["verdict"] != "PASS")
