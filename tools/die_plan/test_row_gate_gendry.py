"""GENDRY-AT-GATE (QC-INT-R3 11-27 hub 4362dac1497, P-FALSE-GREEN): row_gate never passed its finished bind to PRE, so GENDRY
skipped every kit-RTL type in every gate.  The concurrent PRE-DIFF now skips GENDRY, and after a clean strict bind one GENDRY-only
PRE runs with --elab-dir = the gate's bind, so a kit-RTL row is generated from the bound RTL, not skipped."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import plan_gate_pre as P  # noqa: E402
import row_gate as RG  # noqa: E402
import test_pre_gendry_1123 as TG  # noqa: E402


def _arg(cmd, flag):
    return cmd[cmd.index(flag) + 1]


def test_gendry_pre_cmd_runs_only_gendry_on_the_gate_bind(tmp_path):
    cmd = RG.gendry_pre_cmd(tmp_path / "L", "p/plan.json", "p/base.json", "ab.json", tmp_path / "out/bind", tmp_path / "g.json",
                            base_tree=tmp_path / "LB")
    assert _arg(cmd, "--elab-dir") == str(tmp_path / "out/bind")
    assert _arg(cmd, "--base") == "p/base.json" and _arg(cmd, "--base-tree") == str(tmp_path / "LB")
    skipped = {cmd[i + 1] for i, x in enumerate(cmd) if x == "--skip"}
    assert skipped == set(P.CLASSES) - set(RG.BOUND_PRE_CLASSES) and "GENDRY" in RG.BOUND_PRE_CLASSES   # ROW-OWN-BIND: all bind-reading classes


def test_concurrent_pre_diff_leaves_gendry_to_the_bound_pass():
    src = Path(RG.__file__).read_text()
    pre = src[src.index("    def pre():"):src.index("    def adv():")]
    assert "BOUND_PRE_CLASSES" in pre                     # no unbound GENDRY / bound check (ROW-OWN-BIND: they run on the gate bind only)
    assert "gendry_pre_cmd(L, prel, a.base, a.asbuilt, out / \"bind\"" in src


def test_kitrtl_row_is_generated_from_the_gate_bind_not_skipped(tmp_path):
    pn, pb, _ = TG.kplans(tmp_path)
    bind = tmp_path / "out" / "bind"
    bind.mkdir(parents=True)
    (bind / "bind_report.json").write_text("{}")             # a clean strict bind of the gate
    cmd = RG.gendry_pre_cmd(tmp_path, str(pn), str(pb), str(tmp_path / "ab.json"), bind, tmp_path / "g.json")
    gen = []

    def runner(c, cwd, timeout):
        if "kit-rtl" in c:
            return 0, ""
        gen.append((c[c.index("--types") + 1], "--kit-rtl" in c))
        return 0, ""
    out = P.check_gendry(tmp_path, pn, pb, env={}, runner=runner, elab_dir=_arg(cmd, "--elab-dir"), asbuilt=tmp_path / "ab.json")
    assert ("k", True) in gen                                 # the kit-RTL type k is generated, from the bound RTL
    assert not any("GENDRY-SKIPPED" in x or "GENDRY-KITRTL" in x for x in out), out


def test_without_the_bind_the_kitrtl_row_would_be_skipped(tmp_path):
    pn, pb, _ = TG.kplans(tmp_path)
    out = P.check_gendry(tmp_path, pn, pb, env={}, runner=lambda c, cwd, timeout: (0, ""))
    assert any(x.startswith("FAIL GENDRY-SKIPPED") for x in out)   # the old gate path: why the bound pass is needed


def test_gendry_lease_survives_cached_gate_and_pre_launch(tmp_path, monkeypatch):
    monkeypatch.syspath_prepend(str(P.GENDRY_ACTION.parent))
    import ot_action
    env = ot_action.stage_env({"OT_HEAVY_THREADS": "6", "OT_RUN_THREADS": "8"})
    log = tmp_path / "pre.log"
    code = ("import os,sys; sys.path.insert(0,sys.argv[1]); import plan_gate_pre as p; "
            "print(p.gendry_jobs(os.environ,ncpu=96,load=0))")
    rc, _ = RG.run_logged([sys.executable, "-I", "-c", code, str(Path(P.__file__).parent)],
                          str(tmp_path), env, str(log))
    assert rc == 0
    assert log.read_text().splitlines()[-1] == "6"
