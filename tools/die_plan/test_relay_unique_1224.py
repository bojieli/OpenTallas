"""RELAY-UNIQUE 12-24 (KVROW, kv_leaf t2): duplicate relay names / qs in a bound reset tree are an error at the bind (receipt writer) and in apply_extra_relays, not 100 min later in kit_rtl."""
import json
import subprocess
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import bound_reset_contract as B  # noqa: E402
import reset_tree as RT  # noqa: E402


def relay(name, q, kind="tree", d="rst_root_n", depth=1, xy=(10.0, 10.0)):
    return dict(name=name, q=q, kind=kind, d=d, depth=depth, xy=list(xy), tap=None)


def tree(*rs):
    return {"root": [0.0, 0.0], "relays": list(rs), "max_hop_um": 1.0, "n_tree": len(rs)}


def test_a_duplicate_name_or_q_is_reported():
    assert RT.relay_collisions(tree(relay("u_rrl_1", "rst_rl_1"), relay("u_rrl_2", "rst_rl_2"))) == []
    bad = RT.relay_collisions(tree(relay("u_rrl_1872", "rst_n_t3"), relay("u_rrl_1872", "rst_rl_1872", "stand_in")))
    assert len(bad) == 1 and "name 'u_rrl_1872'" in bad[0]
    bad = RT.relay_collisions(tree(relay("u_rrl_1", "rst_rl_5"), relay("u_rrl_2", "rst_rl_5")))
    assert len(bad) == 1 and "q 'rst_rl_5'" in bad[0]


def test_a_stand_in_not_above_the_generated_relays_is_reported():
    bad = RT.relay_collisions(tree(relay("u_rrl_1", "rst_rl_1872"), relay("u_rrl_2", "rst_rl_1872", "stand_in")))
    assert any("not above the highest generated relay rst_rl_1872" in b for b in bad)
    assert RT.relay_collisions(tree(relay("u_rrl_1", "rst_rl_1872"), relay("u_rrl_9", "rst_rl_1873", "stand_in"))) == []


def test_the_receipt_writer_refuses_a_duplicate_and_writes_a_unique_tree(tmp_path, monkeypatch):
    monkeypatch.setattr(RT, "tcl_text", lambda tr: "# tcl\n")                      # the tcl of a full tree is not under test here
    f = tmp_path / "m.sv"
    f.write_text("module m; endmodule\n")
    with pytest.raises(ValueError, match="not unique"):
        B.emitted(f, "t2", tree(relay("u_rrl_7", "rst_n_t1"), relay("u_rrl_7", "rst_rl_7", "stand_in")))
    assert not f.with_suffix(".reset_tree.json").exists()
    B.emitted(f, "t2", tree(relay("u_rrl_7", "rst_n_t1"), relay("u_rrl_8", "rst_rl_8", "stand_in")))
    assert f.with_suffix(".reset_tree.json").exists()


def test_the_receipt_check_command_names_the_duplicate(tmp_path):
    good, bad = tmp_path / "good.reset_tree.json", tmp_path / "bad.reset_tree.json"
    good.write_text(json.dumps({"tree": tree(relay("a", "q1"), relay("b", "q2"))}))
    bad.write_text(json.dumps({"tree": tree(relay("a", "q1"), relay("a", "q2"))}))
    cmd = [sys.executable, "-I", str(Path(B.__file__)), "check"]
    r = subprocess.run(cmd + [str(good)], capture_output=True, text=True)
    assert r.returncode == 0 and r.stdout.startswith("OK")
    r = subprocess.run(cmd + [str(good), str(bad)], capture_output=True, text=True)
    assert r.returncode == 1 and "FAIL" in r.stdout and "relay name 'a'" in r.stdout


def test_apply_extra_relays_stops_on_a_collision_it_cannot_fix():
    T = tree(relay("u_rrl_1", "rst_rl_1", d="rst_root_n", depth=1), relay("u_rrl_2", "rst_rl_1", d="rst_root_n", depth=1, xy=(20.0, 10.0)))   # a generated q twice
    row = dict(name="rst_rl_9", xy=[15.0, 10.0], depth=2, parent="rst_rl_1", reason="stand-in")
    with pytest.raises(RT.ResetError, match="relay q 'rst_rl_1'"):
        RT.apply_extra_relays(T, [row], 100.0, (100.0, 100.0))
    T = tree(relay("u_rrl_1", "rst_rl_1"))
    out = RT.apply_extra_relays(T, [row], 100.0, (100.0, 100.0))
    assert [r["q"] for r in out["relays"]] == ["rst_rl_1", "rst_rl_9"]
