"""KV-HGRR: the er-owner PREHIT row rewrites both leaves exactly once, refuses a changed or already rewritten source."""
import hashlib
import json
import re
import shutil
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import rows_kv_hgrr as R  # noqa: E402

ROOT = HERE.parents[1]


@pytest.mark.parametrize("rel", R.LEAVES)
def test_transform_replaces_the_same_cycle_compare(rel):
    new = R.transform((ROOT / rel).read_text(), rel)
    assert "hit_q<=0;" in new and "hit_q[k]<=dv[4][k] && da[4][11*k+3+:3]==owner_q;" in new
    assert "if(hit_q[k]) begin" in new and "if(pv_q[k] && hit_q[k]) fault<=1;" in new
    with pytest.raises(ValueError):
        R.transform(new, rel)
    with pytest.raises(ValueError):
        R.transform((ROOT / rel).read_text().replace("if(dv[5][k]", "if(dv[5][ k]"), rel)


def _yosys():
    y = Path.home() / ".local/opentallas-tools/yosys-0.68/bin/yosys"
    return str(y) if y.is_file() else shutil.which("yosys")


def _tree(tmp_path, stale=None):
    """a sealed gate tree: linked leaves, as-built and split-lane reference with a receipt of each original leaf body"""
    import bind_elab as E
    receipts = []
    for rel in R.LEAVES:
        (tmp_path / rel).parent.mkdir(parents=True, exist_ok=True)
        (tmp_path / ("src_" + Path(rel).name)).write_bytes((ROOT / rel).read_bytes())
        (tmp_path / rel).symlink_to(tmp_path / ("src_" + Path(rel).name))
        mod = re.search(r"^module\s+(\w+)", (ROOT / rel).read_text(), re.M).group(1)
        sha = hashlib.sha256(E.module_body(ROOT / rel, mod).encode()).hexdigest()
        receipts.append(dict(kind="module", module=mod, file=rel, sha256="0" * 64 if stale == rel else sha))
    (tmp_path / "pd").mkdir()
    (tmp_path / "pd/ref.json").write_text(json.dumps(dict(rtl_sources=receipts, payload_sha256="p", lanes=[1])))
    (tmp_path / "pd/ab.json").write_text(json.dumps(dict(split_lane_reference="pd/ref.json", k=2)))
    (tmp_path / "in.json").write_text(json.dumps({"k": 1}))
    for rel in R.LEAVES:
        (tmp_path / rel).parent.chmod(0o555)
    (tmp_path / "pd").chmod(0o555)
    return receipts


@pytest.fixture
def yosys_env(monkeypatch):
    if not _yosys():
        pytest.skip("no yosys")
    monkeypatch.setenv("OT_YOSYS", _yosys())
    monkeypatch.setenv("OT_DIE_PLAN_TOOLS", str(HERE))


def test_row_rewrites_the_tree_copy_and_rereceipts(tmp_path, monkeypatch, yosys_env):
    old = _tree(tmp_path)
    monkeypatch.chdir(tmp_path)
    assert R.main(["in.json", "out.json", "rep.json", "pd/ab.json"]) == 0
    assert json.loads((tmp_path / "out.json").read_text()) == {"k": 1}
    for rel in R.LEAVES:
        assert R.MARK in (tmp_path / rel).read_text()
        assert (tmp_path / ("src_" + Path(rel).name)).read_bytes() == (ROOT / rel).read_bytes()
    ab = json.loads((tmp_path / "pd/ab.json").read_text())
    assert ab == dict(split_lane_reference="pd/ref_PREHIT.json", k=2)
    ref = json.loads((tmp_path / "pd/ref_PREHIT.json").read_text())
    assert ref["lanes"] == [1] and ref["payload_sha256"] == "p"
    import bind_elab as E
    for e, o in zip(ref["rtl_sources"], old):
        assert e["sha256"] != o["sha256"]
        assert e["sha256"] == hashlib.sha256(E.module_body(tmp_path / e["file"], e["module"]).encode()).hexdigest()
    assert (tmp_path / "pd/ref_PREHIT.json.rereceipt.json").is_file()
    assert json.loads((tmp_path / "pd/ref.json").read_text())["rtl_sources"] == old


def test_stale_reference_is_refused_and_nothing_changes(tmp_path, monkeypatch, yosys_env):
    _tree(tmp_path, stale=R.LEAVES[1])
    monkeypatch.chdir(tmp_path)
    with pytest.raises(ValueError, match="not the tree this reference was frozen from"):
        R.main(["in.json", "out.json", "rep.json", "pd/ab.json"])
    for rel in R.LEAVES:
        assert (tmp_path / rel).is_symlink() and R.MARK not in (tmp_path / rel).read_text()
    assert not (tmp_path / "pd/ref_PREHIT.json").exists()
    assert json.loads((tmp_path / "pd/ab.json").read_text())["split_lane_reference"] == "pd/ref.json"


def test_proof_and_mutant():
    yosys = Path.home() / ".local/opentallas-tools/yosys-0.68/bin/yosys"
    if not (yosys.is_file() or shutil.which("yosys")):
        pytest.skip("no yosys")
    import subprocess
    import tempfile
    d = tempfile.mkdtemp()
    p = ROOT / "physical/die_plan/qwen_kvsys/hgrr_1203/eq/prehit.py"
    if not p.is_file():
        pytest.skip("proof script not in this checkout")
    r = subprocess.run([sys.executable, str(p), d, "--owner", "5"], capture_output=True, text=True, timeout=2400)
    assert r.returncode == 0 and "PASS" in r.stdout, r.stdout + r.stderr
