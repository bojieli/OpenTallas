"""KV-DIEPLAN unified strip row (rows_kv_hgstrip.py): mask.children int vs list, tools-path order, the CUTS declaration line."""
import ast
import os
import subprocess
import sys
import types
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import rows_kv_hgstrip as H  # noqa: E402

ROW = HERE / "rows_kv_hgstrip.py"


def side_base(mask):
    side = {"collector": {"types": {"T": {"mask": mask, "local_sources": [], "children": []}}}}
    return side, {"partition_types": {"T": {}}}


def test_mask_children_int_is_not_iterated_and_list_is_shifted():
    side, base = side_base({"children": 30, "up_xy": [100.0, 5.0]})       # kv3_pv* types: an int count, no coordinates
    n, bad = H.shift_collector_geometry(side, {"T"}, 129.6, base)[:2]
    assert side["collector"]["types"]["T"]["mask"]["children"] == 30
    assert side["collector"]["types"]["T"]["mask"]["up_xy"][0] == 229.6 and n["mask_points"] == 1
    side, base = side_base({"children": [{"xy_um": [10.0, 2.0]}, {"pin_xy_um": [20.0, 3.0]}], "up_xy": [100.0, 5.0]})
    n, bad = H.shift_collector_geometry(side, {"T"}, 129.6, base)[:2]
    ch = side["collector"]["types"]["T"]["mask"]["children"]
    assert ch[0]["xy_um"][0] == 139.6 and ch[1]["pin_xy_um"][0] == 149.6 and n["mask_points"] == 3


def run_main(env_extra, cwd, tmp_path):
    """run the row's main() up to its rigid_refloor import; each fake tools dir's rigid_refloor names itself and exits"""
    env = {k: v for k, v in os.environ.items() if k not in ("OT_KVS_TOOLS", "OT_DIE_PLAN_TOOLS")}
    env.update(env_extra)
    r = subprocess.run([sys.executable, "-I", str(ROW), "in.json", "out.json", "rep.json"], cwd=cwd, env=env, capture_output=True, text=True)
    return r.stdout + r.stderr


def fake_tools(d, name):
    d.mkdir(parents=True, exist_ok=True)
    (d / "rigid_refloor.py").write_text(f"raise SystemExit('TOOLS={name}')\n")
    return d


def test_tools_path_order_kvs_then_die_plan_then_cwd(tmp_path):
    a, b = fake_tools(tmp_path / "a", "KVS"), fake_tools(tmp_path / "b", "DIEPLAN")
    cwd = tmp_path / "cwd"
    fake_tools(cwd / "tools" / "die_plan", "CWD")
    assert "TOOLS=KVS" in run_main({"OT_KVS_TOOLS": str(a), "OT_DIE_PLAN_TOOLS": str(b)}, cwd, tmp_path)
    assert "TOOLS=DIEPLAN" in run_main({"OT_DIE_PLAN_TOOLS": str(b)}, cwd, tmp_path)
    assert "TOOLS=CWD" in run_main({}, cwd, tmp_path)
    assert "TOOLS=KVS" in run_main({"OT_KVS_TOOLS": str(a)}, cwd, tmp_path)


def _exec_assign(target_src, ns):
    """evaluate the row's own assignment statement `target = ...` found in main() with the names of ns"""
    tree = ast.parse(ROW.read_text())
    main = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == "main")
    for node in ast.walk(main):
        if isinstance(node, ast.Assign) and ast.unparse(node.targets[0]) == target_src:
            exec(compile(ast.Module([node], []), str(ROW), "exec"), ns)
            return ns
    raise AssertionError(f"no assignment {target_src} in main()")


def declaration(FS, old_fs, s=129.6, tot=259.2):
    ns = dict(FS=FS, r6=lambda v: round(v, 6), old_fs=old_fs, s=s, tot=tot, plan={}, tn="T", pt={})
    _exec_assign("_dc", ns)
    _exec_assign("_cuts", ns)
    FSK = FS.KEY
    ns["plan"].setdefault(FSK, {})
    # the declaration write is a subscript assignment: evaluate it via exec of the statement
    tree = ast.parse(ROW.read_text())
    main = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == "main")
    for node in ast.walk(main):
        if isinstance(node, ast.Assign) and "FS.KEY" in ast.unparse(node.targets[0]) and "setdefault" in ast.unparse(node.targets[0]):
            exec(compile(ast.Module([node], []), str(ROW), "exec"), ns)
            return ns["plan"][FSK]["T"]
    raise AssertionError("no frame-shift declaration write in main()")


def test_cuts_of_an_earlier_spread_row_follow_the_west_strip_and_old_tools_still_work():
    with_cuts = types.SimpleNamespace(KEY="frame_shift_um", decl_cuts=lambda d: [tuple(c) for c in (d[2] if len(d) > 2 else [])])
    d = declaration(with_cuts, [10.0, 20.0, [[100.0, 7.0], [200.0, 9.0]]])
    assert d == [139.6, 279.2, [[229.6, 7.0], [329.6, 9.0]]]                      # cuts kept, shifted by the west strip
    assert declaration(with_cuts, [10.0, 20.0]) == [139.6, 279.2]                  # no earlier cuts: the 2-element form
    old_tools = types.SimpleNamespace(KEY="frame_shift_um")                        # an older frame_shift without decl_cuts
    assert declaration(old_tools, [10.0, 20.0]) == [139.6, 279.2]
