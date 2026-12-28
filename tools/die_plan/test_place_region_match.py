import json

import place_region_match as M

NET = [r"  \$paramod$1\kreg  \u.g_ob_g_s_1_g_g_0_u_op  (", "  DFFHQNx1 \\u.g_ob_g_s_1_g_g_0_u_op.q_reg_0  ("]


def run(tmp_path, stage):
    plan = tmp_path / "p.json"
    plan.write_text(json.dumps({"partition_types": {"t": {"place_regions": [
        {"name": "ob0", "inst_re": rf"g_ob[._]g_s(\[{stage}\]|_{stage})[._]g_g(\[0\]|_0)[._]u_op"}]}}}))
    net = tmp_path / "n.v"
    net.write_text("\n".join(NET) + "\n")
    return M.main([str(plan), "--type", "t", "--netlist", str(net)])


def test_matching_region_passes(tmp_path):
    assert run(tmp_path, 1) == 0


def test_region_that_matches_nothing_fails(tmp_path, capsys):
    assert run(tmp_path, 0) == 4
    assert "NOMATCH ob0" in capsys.readouterr().out


def test_region_holding_only_macros_fails(tmp_path, capsys):
    plan = tmp_path / "p.json"
    plan.write_text(json.dumps({"partition_types": {"t": {"hard_cores": [{"module": "core"}], "place_regions": [
        {"name": "m", "inst_re": "u_c"}]}}}))
    net = tmp_path / "n.v"
    net.write_text("  core u_c0 (\n")
    assert M.main([str(plan), "--type", "t", "--netlist", str(net)]) == 4
    assert "MACROONLY m" in capsys.readouterr().out


def test_gate_class_red_then_green(tmp_path):
    import plan_gate_pre as G
    plan = tmp_path / "p.json"
    plan.write_text(json.dumps({"partition_types": {"t": {"place_regions": [{"name": "r", "inst_re": "u_a"}]}}}))
    net = tmp_path / "n.v"
    net.write_text("  cellx u_b0 (\n")
    assert G.check_regionmatch(plan)[0].startswith("LIST REGIONMATCH-NONETLIST 1 type(s)")
    assert G.check_regionmatch(plan, [f"t={net}"])[0].startswith("FAIL REGIONMATCH type t: 1 region(s) match no instance")
    net.write_text("  cellx u_a0 (\n")
    assert G.check_regionmatch(plan, [f"t={net}"]) == []


def test_gate_class_can_be_skipped():
    import plan_gate_pre as G
    assert "REGIONMATCH" in G.CLASSES
