"""A file under results/ that a tool reads at run time must be in the hub snapshot AND in the host copy (s81_svc_memory_closure.idx_fit, rt bae6179cc3dd)."""
import importlib.machinery
import importlib.util
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "tools/die_plan"))


def load(monkeypatch):
    for k in ("MQ_SPARSE", "OT_RT_HOST_PATHS"):
        monkeypatch.delenv(k, raising=False)
    loader = importlib.machinery.SourceFileLoader("ots_data", str(HERE / "ot-tools-sync"))
    mod = importlib.util.module_from_spec(importlib.util.spec_from_loader("ots_data", loader))
    loader.exec_module(mod)
    return mod


def git(d, *args):
    return subprocess.run(["git", "-C", str(d), *args], check=True, capture_output=True, text=True).stdout


def test_the_idx_fit_memory_is_in_the_snapshot_and_in_the_host_copy(monkeypatch, tmp_path):
    import s81_svc_idx_fit as IDX
    m = load(monkeypatch)
    assert any(IDX.FIT_MEM.startswith(p + "/") for p in m.HOST_PATHS)
    repo = tmp_path / "r"
    for f in (IDX.FIT_MEM, "results/other/big.json", "tools/a.py"):
        (repo / f).parent.mkdir(parents=True, exist_ok=True)
        (repo / f).write_text("x\n")
    git(tmp_path, "init", "-q", str(repo))
    git(repo, "add", ".")
    git(repo, "-c", "user.email=t@t", "-c", "user.name=t", "commit", "-qm", "c")
    git(repo, "sparse-checkout", "set", "--no-cone", *m.SPARSE)          # as materialize() does
    assert (repo / IDX.FIT_MEM).is_file() and (repo / "tools/a.py").is_file()
    assert not (repo / "results/other/big.json").exists()               # the rest of results/ stays out
