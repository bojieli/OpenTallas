"""KV-HGRR: the er-owner PREHIT row rewrites both leaves exactly once, refuses a changed or already rewritten source."""
import json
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


def test_row_rewrites_the_tree_copy_only(tmp_path, monkeypatch):
    for rel in R.LEAVES:
        (tmp_path / rel).parent.mkdir(parents=True, exist_ok=True)
        (tmp_path / ("src_" + Path(rel).name)).write_bytes((ROOT / rel).read_bytes())
        (tmp_path / rel).symlink_to(tmp_path / ("src_" + Path(rel).name))
    (tmp_path / "in.json").write_text(json.dumps({"k": 1}))
    for rel in R.LEAVES:
        (tmp_path / rel).parent.chmod(0o555)
    monkeypatch.chdir(tmp_path)
    assert R.main(["in.json", "out.json", "rep.json"]) == 0
    assert json.loads((tmp_path / "out.json").read_text()) == {"k": 1}
    for rel in R.LEAVES:
        assert R.MARK in (tmp_path / rel).read_text()
        assert (tmp_path / ("src_" + Path(rel).name)).read_bytes() == (ROOT / rel).read_bytes()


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
