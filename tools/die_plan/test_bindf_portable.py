"""BINDF-PORTABLE-1129 (S81-INT-R3 D3: bind.f named 109 sources under s81-allfix-int/c9seal_tree/rtl, removed on intel1): bind.f sources
carry a tree root + content hashes (bind_sources.json); readers map a missing path onto another copy of the tree only on a hash match."""
import json
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import bind_elab as E  # noqa: E402
import bind  # noqa: E402


def _tree(root, body="module m; endmodule\n"):
    (root / "rtl" / "lib").mkdir(parents=True)
    (root / "rtl" / "lib" / "m.sv").write_text(body)
    (root / "physical" / "x").mkdir(parents=True)
    (root / "physical" / "x" / "n.v").write_text("module n; endmodule\n")
    return [str(root / "rtl" / "lib" / "m.sv"), str(root / "physical" / "x" / "n.v")]


def _bind(tmp_path, srcs, base):
    out = tmp_path / "out"
    out.mkdir()
    (out / "bind.f").write_text("\n".join(srcs) + "\n")
    E.bindf_record(out, base, srcs)
    return out


def test_record_names_root_and_hashes(tmp_path):
    a = tmp_path / "c9seal_tree"
    srcs = _tree(a)
    out = _bind(tmp_path, srcs, a)
    rec = json.loads((out / E.BIND_SOURCES).read_text())
    assert rec["base"] == str(a.resolve()) and set(rec["sha256"]) == set(srcs)


def test_removed_tree_maps_onto_a_copy_with_the_same_content(tmp_path):
    a = tmp_path / "c9seal_tree"
    srcs = _tree(a)
    out = _bind(tmp_path, srcs, a)
    b = tmp_path / "formF_tree"
    shutil.copytree(a, b)
    shutil.rmtree(a)
    got, missing = E.bindf_paths(out, b)
    assert missing == [] and got == [str(b / "rtl/lib/m.sv"), str(b / "physical/x/n.v")]
    assert bind.bindf_prefer(out, b) == got


def test_a_copy_with_other_content_is_missing_not_silently_read(tmp_path):
    a = tmp_path / "c9seal_tree"
    srcs = _tree(a)
    out = _bind(tmp_path, srcs, a)
    b = tmp_path / "other"
    _tree(b, body="module m; wire changed; endmodule\n")
    shutil.rmtree(a)
    got, missing = E.bindf_paths(out, b)
    assert missing == [str(a / "rtl/lib/m.sv")] and got[1] == str(b / "physical/x/n.v")
    assert bind.bindf_prefer(out, b) == [str(b / "physical/x/n.v")]


def test_existing_paths_and_old_binds_are_unchanged(tmp_path):
    a = tmp_path / "tree"
    srcs = _tree(a)
    out = _bind(tmp_path, srcs, a)
    assert E.bindf_paths(out, a) == (srcs, [])
    (out / E.BIND_SOURCES).unlink()                  # a bind written before the record
    assert E.bindf_paths(out, a) == (srcs, [])
    assert E.bindf_paths(tmp_path / "none", a) == ([], [])
