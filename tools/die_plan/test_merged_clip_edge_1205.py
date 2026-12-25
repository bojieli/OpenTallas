"""MDRC-EMPTY 12-05: (1) a marker made by a window's own clip boundary does not gate, but a marker near that window's core, or the
same shape seen inside another window, still does; (2) cells empty inside a filled core are reported by the parent verdict from the
merged layout itself, without a <core>.gds.json."""
import json
from pathlib import Path

import merged_gds_drc as M

DBU = 0.00025


def d(v):
    return round(v / DBU)


def lyrdb(path, markers):
    items = "".join("<item><category>'%s'</category><values><value>box: (%f,%f;%f,%f)</value></values></item>" % ((c,) + tuple(b))
                    for c, b in markers)
    path.write_text("<report-database><items>%s</items></report-database>" % items)


def run(tmp_path, merged_by_window, insts, extra_cells=None):
    win = tmp_path / "win"
    win.mkdir()
    cells = dict(dbu=DBU, hard_core_insts=[dict(master="leaf", bbox=b) for b in insts], empty_allowed=[], **(extra_cells or {}))
    g = M.WINDOW_MARGIN_UM
    boxes = [dict(i=i, master="leaf", bbox=[b[0] - g, b[1] - g, b[2] + g, b[3] + g]) for i, b in enumerate(insts)]
    for kind in ("merged", "parent_only", "macros_only"):
        (win / (kind + "_windows.json")).write_text(json.dumps(boxes))
        for i in range(len(insts)):
            lyrdb(win / ("%s_%d.lyrdb" % (kind, i)), merged_by_window[i] if kind == "merged" else [])
    for i in range(len(insts)):
        (win / ("shorts_%d.json" % i)).write_text("{}")
    (tmp_path / "parent_cells.json").write_text(json.dumps(cells))
    return M.window_compare(tmp_path, cells)


LOWER, UPPER = [9.288, 4.8, 182.088, 114.96], [9.288, 117.12, 182.088, 227.28]


def test_sliver_on_the_neighbour_window_edge_does_not_gate(tmp_path):
    # the measured marker of qfd_tile_nk_a0c: 8 nm sliver on the top edge (114.96 + 5) of the lower romleaf's window
    cmp = run(tmp_path, [[("M4.W.1", (162.619, 119.952, 182.243, 119.96))], []], [LOWER, UPPER])
    assert cmp["new_markers"] == 0 and cmp["new_hardcore"] == 0
    assert cmp["clip_edge_markers"] == 1


def test_the_same_marker_inside_the_owning_window_still_gates(tmp_path):
    m = [("M4.W.1", (162.619, 119.952, 182.243, 119.96))]
    cmp = run(tmp_path, [m, m], [LOWER, UPPER])
    assert cmp["new_hardcore"] == 1 and cmp["clip_edge_markers"] == 1


def test_edge_marker_reaching_its_own_core_still_gates(tmp_path):
    cmp = run(tmp_path, [[("M4.S.1", (100.0, 110.0, 100.1, 119.96))], []], [LOWER, UPPER])
    assert cmp["new_hardcore"] == 1 and cmp["clip_edge_markers"] == 0


def test_interior_marker_gates(tmp_path):
    cmp = run(tmp_path, [[("M4.W.1", (100.0, 116.0, 100.1, 116.008))], []], [LOWER, UPPER])
    assert cmp["new_markers"] == 1 and cmp["clip_edge_markers"] == 0


def test_layout_empties_reported_without_a_core_gds_json(tmp_path):
    (tmp_path / "parent_cells.json").write_text(json.dumps(dict(nested_cells_empty=dict(core=["ot_qwen_tile_node", "ot_rom_4096x266_m8"]))))
    assert M.layout_empties(tmp_path) == dict(core=["ot_qwen_tile_node", "ot_rom_4096x266_m8"])
    assert M.nested_logic_empty(tmp_path, [("core", str(tmp_path / "core.gds"))]) == dict(core=["ot_qwen_tile_node"])
