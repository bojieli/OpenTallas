"""BIND-TOL row tool: idempotent, fails closed on an unmatched rule, unresolved entries never applied."""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import latency_tol as LT  # noqa: E402
import rows_latency_tol as RT  # noqa: E402
import test_lane_asbuilt_latency as TL  # noqa: E402

SETS = {"sets": {"a": {"rules": [dict(type="R", port="i", tol="any")], "unresolved": [dict(what="x", why="unknown bus")]},
                 "bad": {"rules": [dict(type="R", port="nope", tol=1)]}}}


def files(tmp_path):
    (tmp_path / "in.json").write_text(json.dumps(TL.plan()))
    (tmp_path / "rules.json").write_text(json.dumps(SETS))
    return [str(tmp_path / n) for n in ("in.json", "out.json", "rep.json")]


def test_idempotent_and_applies(tmp_path):
    i, o, r = files(tmp_path)
    assert RT.main([i, o, r, "--rules", str(tmp_path / "rules.json"), "--set", "a"]) == 0
    out = json.loads(Path(o).read_text())
    assert LT.lane_tols(out) == {"L0": "any"} and json.loads(Path(r).read_text())["unresolved_not_applied"][0]["what"] == "x"
    b1 = Path(o).read_bytes()
    Path(i).write_bytes(b1)
    assert RT.main([i, o, r, "--rules", str(tmp_path / "rules.json"), "--set", "a"]) == 0
    assert Path(o).read_bytes() == b1 and json.loads(Path(r).read_text())["already_present"] == 1


def test_unmatched_rule_fails_closed(tmp_path):
    i, o, r = files(tmp_path)
    assert RT.main([i, o, r, "--rules", str(tmp_path / "rules.json"), "--set", "bad"]) == 3
    assert not Path(o).exists()
    assert RT.main([i, o, r, "--rules", str(tmp_path / "rules.json"), "--set", "a", "--set", "bad", "--skip-unmatched"]) == 0
    assert LT.lane_tols(json.loads(Path(o).read_text())) == {"L0": "any"}
