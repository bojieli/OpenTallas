"""QC glue co-bind row: applies the pinned pair image only on the pinned base, never through a hard link."""
import hashlib, json, os, sys
from pathlib import Path
import pytest
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import rows_qc_glue_cobind as R                    # noqa: E402

NEWSRC = ROOT / R.REL
OLDSRC = ROOT / "results/rtl/kv_img_mu833_1203_onet/d2d_cal_image.svh"


def tree(tmp_path, content):
    d = tmp_path / "t" / R.REL
    d.parent.mkdir(parents=True)
    d.write_bytes(content)
    plan = tmp_path / "in.json"
    plan.write_text(json.dumps(dict(partition_types=dict(glue=dict(module="qfd_qc_glue_part")))))
    return d, (plan, tmp_path / "out.json", tmp_path / "rep.json", tmp_path / "t")


def test_committed_include_is_the_pinned_payload_and_the_record():
    sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
    assert sha(NEWSRC) == R.NEW == sha(ROOT / R.RECORD / "d2d_cal_image.svh")
    assert sha(OLDSRC) == R.BASE


def test_applies_on_base_and_leaves_a_hard_linked_base_alone(tmp_path):
    dst, a = tree(tmp_path, OLDSRC.read_bytes())
    keep = tmp_path / "base_inode"
    os.link(dst, keep)
    rep = R.run(NEWSRC, *a)
    assert dst.read_bytes() == NEWSRC.read_bytes() and keep.read_bytes() == OLDSRC.read_bytes()
    assert rep["added_cycles"] == 0
    assert R.NEW[:12] in json.loads(a[1].read_text())["partition_types"]["glue"]["note"]
    R.run(NEWSRC, a[1], a[1], a[2], a[3])                     # idempotent


@pytest.mark.parametrize("which", ["base", "payload"])
def test_refuses_other_bytes(tmp_path, which):
    dst, a = tree(tmp_path, OLDSRC.read_bytes() + (b"\n" if which == "base" else b""))
    src = NEWSRC if which == "base" else OLDSRC
    with pytest.raises(SystemExit):
        R.run(src, *a)
    assert not a[1].exists()
