"""A file under results/ that a tool reads at run time must be in the hub snapshot AND in the host copy (s81_svc_memory_closure.idx_fit, rt bae6179cc3dd)."""
import importlib.machinery
import importlib.util
import json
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


# every repository path of kit_rtl.f + kit_rtl_sim.f of a real service kit (svc rs t1, 12-26)
KIT_PATHS = (HERE / "test_data_kit_paths_svc_rs_1226.txt").read_text().split()
# what a kit may read from the release (the launch tree): memory models and stubs, common RTL, the idx-fit memory
FROM_RELEASE = ("physical/asap7_memory_macros_v2/", "rtl/common/", "rtl/lib/", "results/")


def tracked(path):
    return subprocess.run(["git", "-C", str(ROOT), "cat-file", "-e", f"HEAD:{path}"], capture_output=True).returncode == 0


def test_every_kit_source_path_is_in_the_repository_export():
    assert len(KIT_PATHS) == 60
    assert [p for p in KIT_PATHS if not tracked(p)] == []


def test_every_kit_path_a_kit_takes_from_the_release_is_in_the_snapshot_and_the_host_copy(monkeypatch):
    m = load(monkeypatch)
    want = [p for p in KIT_PATHS if p.startswith(FROM_RELEASE)] + ["results/rtl/s81_svc_idx_fit_1103/dsdv_idx_fit_mem.sv"]
    assert sum("_r0c0" in p for p in want) >= 12                    # the six stubs and six models a lane tree lacked
    dirs = [e.strip("/") + "/" for e in m.SPARSE if not e.startswith(("!", "/*"))]
    for paths in (dirs, [p + "/" for p in m.HOST_PATHS]):
        assert [p for p in want if not p.startswith(tuple(paths))] == []


def test_a_snapshot_made_before_a_host_path_was_added_still_copies(monkeypatch, tmp_path):
    """rsync --relative of a missing source is rc=23: catchup and rollback of older shas would fail (PR-REVIEW, #1815)"""
    rt = tmp_path / "rt"
    rt.mkdir()
    name = "a" * 12
    monkeypatch.setenv("OT_RT_ROOT", str(rt))
    monkeypatch.delenv("OT_RT_HOST_DATA", raising=False)
    m = load(monkeypatch)
    (rt / f"{name}.manifest.json").write_text(json.dumps({"sha": "a" * 40, "made": "t", "files": {"tools/x.py": "0", "rtl/lib/y.sv": "0"}}))
    cmds = []

    def fake_run(cmd, timeout=900, input=None, **k):
        c = " ".join(map(str, cmd))
        cmds.append(c)
        out = "500G\n" if "echo HAVE" in c else "[]\n" if "python3 -I -c" in c else name + "\n" if "readlink current" in c else ""
        return subprocess.CompletedProcess(cmd, 0, out, "")
    monkeypatch.setattr(m, "run", fake_run)
    monkeypatch.setattr(m, "MANIFEST_PY", "")
    ok, note = m._host_sync_unlocked("h1", name, None)
    assert ok, note
    rs = [c for c in cmds if c.startswith("rsync")][0]
    assert f"{name}/./tools " in rs and f"{name}/./rtl/lib " in rs and "results/" not in rs and "rtl/common" not in rs
