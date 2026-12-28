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
