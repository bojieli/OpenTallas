"""ROW-OWN-BIND (FABLE-FLOW-0247 1.11): bind-reading PRE classes run only in the bound PRE, with --elab-dir forced to the gate's own bind"""
import inspect
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import plan_gate_pre as G  # noqa: E402
import row_gate as R  # noqa: E402


def _skips(cmd):
    return {cmd[i + 1] for i, x in enumerate(cmd) if x == "--skip"}


def test_bound_pre_runs_every_bound_class_on_the_gate_bind(tmp_path):
    bind = tmp_path / "out" / "bind"
    cmd = R.gendry_pre_cmd(tmp_path, "p.json", "b.json", "ab.json", bind, tmp_path / "pre_gendry.json")
    assert cmd[cmd.index("--elab-dir") + 1] == str(bind)
    assert not _skips(cmd) & set(R.BOUND_PRE_CLASSES)
    assert _skips(cmd) == set(G.CLASSES) - set(R.BOUND_PRE_CLASSES)


def test_bound_classes_are_pre_classes_and_cover_the_bound_checks():
    assert set(R.BOUND_PRE_CLASSES) <= set(G.CLASSES)
    assert {b.split("-")[0] for b in G.BOUND_CHECKS} <= set(R.BOUND_PRE_CLASSES)


def test_parallel_pre_skips_the_bound_classes():
    src = inspect.getsource(R)
    body = src[src.index("    def pre():"):src.index("    def adv():")]
    assert "BOUND_PRE_CLASSES" in body and "--elab-dir" not in body
