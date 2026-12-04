"""KV-HGRR2: the combined row applies PREHIT then the committed merged leaves, re-receipts, refuses a base it was not built from."""
import hashlib
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import rows_kv_hgrr as R  # noqa: E402
import rows_kv_hgrr2 as C  # noqa: E402

ROOT = HERE.parents[1]
H = ROOT / "physical/die_plan/qwen_kvsys/hgrr2_1203"


def _yosys():
    y = Path.home() / ".local/opentallas-tools/yosys-0.68/bin/yosys"
    return str(y) if y.is_file() else shutil.which("yosys")


def test_committed_sources_are_the_build_of_main():
    r = subprocess.run([sys.executable, "-B", str(H / "build_leaves.py"), "--check"], capture_output=True, text=True)
    assert r.returncode == 0, r.stdout + r.stderr
    man, new = C.sources()
    for rel in C.LEAVES:
        pre = (ROOT / rel).read_text()
        if rel in R.LEAVES:
            pre = R.transform(pre, rel)
        assert C.sha(pre) == man["leaves"][rel]["pre"]


def test_preimage_guard():
    man, _ = C.sources()
    with pytest.raises(ValueError, match="is not the text the merged source was built from"):
        C.preimage_check(man, {C.EP: (ROOT / C.EP).read_text() + "\n"})


def _tree(tmp_path):
    import bind_elab as E
    receipts = []
    for rel in C.LEAVES:
        (tmp_path / rel).parent.mkdir(parents=True, exist_ok=True)
        (tmp_path / ("src_" + Path(rel).name)).write_bytes((ROOT / rel).read_bytes())
        (tmp_path / rel).symlink_to(tmp_path / ("src_" + Path(rel).name))
        mod = Path(rel).stem
        receipts.append(dict(kind="module", module=mod, file=rel, sha256=hashlib.sha256(E.module_body(ROOT / rel, mod).encode()).hexdigest()))
    (tmp_path / "pd").mkdir()
    (tmp_path / "pd/ref.json").write_text(json.dumps(dict(rtl_sources=receipts, payload_sha256="p", lanes=[1])))
    (tmp_path / "pd/ab.json").write_text(json.dumps(dict(split_lane_reference="pd/ref.json", k=2)))
    (tmp_path / "in.json").write_text(json.dumps({"k": 1}))
    return receipts


@pytest.fixture
def env(monkeypatch):
    if not _yosys():
        pytest.skip("no yosys")
    monkeypatch.setenv("OT_YOSYS", _yosys())
    monkeypatch.setenv("OT_DIE_PLAN_TOOLS", str(HERE))


def test_row_end_to_end_with_stage3(tmp_path, monkeypatch, env):
    import bind_elab as E
    old = _tree(tmp_path)
    (tmp_path / "b.py").write_text("import json,sys\nsrc,dst,rep,ab=sys.argv[1:5]\np=json.load(open(src));p['b']=sys.argv[5:]\n"
                                   "json.dump(p,open(dst,'w'));json.dump({'row':'B'},open(rep,'w'))\n")
    monkeypatch.setattr(C, "B_ROW", tmp_path / "b.py")
    monkeypatch.chdir(tmp_path)
    shutil.copytree(C.SRC, tmp_path / "leafsrc")
    monkeypatch.setattr(C, "SRC", tmp_path / "nowhere")          # a row run from a copy names the directory
    assert C.main(["in.json", "out.json", "rep.json", "pd/ab.json", "--leaves", str(tmp_path / "leafsrc"), "--b", "bins"]) == 0
    assert json.loads((tmp_path / "out.json").read_text()) == {"k": 1, "b": ["bins"]}
    _, new = C.sources(tmp_path / "leafsrc")
    for rel in C.LEAVES:
        assert (tmp_path / rel).read_text() == new[rel]
        assert (tmp_path / ("src_" + Path(rel).name)).read_bytes() == (ROOT / rel).read_bytes()
    ab = json.loads((tmp_path / "pd/ab.json").read_text())
    assert ab == dict(split_lane_reference="pd/ref_PREHIT_HGRR2.json", k=2)
    ref = json.loads((tmp_path / ab["split_lane_reference"]).read_text())
    assert ref["lanes"] == [1] and ref["payload_sha256"] == "p"
    for e, o in zip(ref["rtl_sources"], old):
        assert e["sha256"] != o["sha256"]
        assert e["sha256"] == hashlib.sha256(E.module_body(tmp_path / e["file"], e["module"]).encode()).hexdigest()


def test_changed_ep_leaf_is_refused(tmp_path, monkeypatch, env):
    _tree(tmp_path)
    (tmp_path / C.EP).unlink()
    (tmp_path / C.EP).write_text((ROOT / C.EP).read_text() + "// other row\n")
    monkeypatch.chdir(tmp_path)
    with pytest.raises(ValueError, match="rebuild"):
        C.main(["in.json", "out.json", "rep.json", "pd/ab.json"])
    assert "HGRR2" not in (tmp_path / C.EP).read_text()


def test_g_proof_and_mutants():
    if not _yosys():
        pytest.skip("no yosys")
    import tempfile
    r = subprocess.run([sys.executable, "-B", str(H / "G/g_proof.py"), tempfile.mkdtemp()], capture_output=True, text=True, timeout=2400)
    assert r.returncode == 0 and "G PROOFS PASS" in r.stdout, r.stdout + r.stderr
