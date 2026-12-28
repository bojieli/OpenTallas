"""VERIFY-OWN-FILES 12-26: `bind.py verify` in a copied bind folder read the original's RTL and passed a planted fault."""
import json
import os
import shutil
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import bind_verify as V  # noqa: E402


@pytest.fixture
def bound(tmp_path):
    tree, out = tmp_path / "tree", tmp_path / "bound"
    for f in (tree / "rtl/leaf.sv", tree / "rtl/extra.sv", out / "rtl/cells.sv", out / "rtl/x_bound_top.sv"):
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text("module m; endmodule\n")
    write(out, [out / "rtl/cells.sv", out / "rtl/x_bound_top.sv"], [tree / "rtl/leaf.sv"], [tree / "rtl/extra.sv"])
    return out


def write(out, gen, lib, extra):
    gen, lib, extra = ([str(x) for x in v] for v in (gen, lib, extra))
    (out / "bind_report.json").write_text(json.dumps(dict(files=gen, extra_lib=extra)))
    (out / "asbuilt_sources.json").write_text(json.dumps(dict(lib=lib)))
    (out / "bind.f").write_text("\n".join(lib + extra + gen) + "\n")


def check(out):
    return V.other_bind_files(out, json.loads((out / "bind_report.json").read_text()), json.loads((out / "asbuilt_sources.json").read_text()))


def test_own_folder_with_sources_outside_passes(bound):
    assert check(bound) == []


def test_a_copy_is_refused(bound, tmp_path):
    shutil.copytree(bound, tmp_path / "copy")
    bad = check(tmp_path / "copy")
    assert len(bad) == 4 and all(str(bound) in x for x in bad)


def test_a_copy_is_refused_after_the_original_is_gone(bound, tmp_path):
    shutil.move(bound, tmp_path / "moved")
    assert len(check(tmp_path / "moved")) == 4


@pytest.mark.parametrize("name", ["bind_report.json", "bind.f"])
def test_a_half_rewritten_copy_is_refused(bound, tmp_path, name):
    c = tmp_path / "copy"
    shutil.copytree(bound, c)
    (c / name).write_text((c / name).read_text().replace(str(bound), str(c)))
    assert len(check(c)) == 2
    for n in ("bind_report.json", "bind.f"):
        (c / n).write_text((c / n).read_text().replace(str(bound), str(c)))
    assert check(c) == []


def test_a_library_file_written_by_another_bind_is_refused(bound, tmp_path):
    other = tmp_path / "other"
    (other / "rtl").mkdir(parents=True)
    (other / "rtl/leaf_v.sv").write_text("")
    write(other, [other / "rtl/leaf_v.sv"], [], [])
    write(bound, [bound / "rtl/cells.sv"], [other / "rtl/leaf_v.sv"], [])
    assert {x.split(":")[0] for x in check(bound)} == {"bind.f", "asbuilt_sources.json"}


def test_a_link_to_the_folder_and_a_tree_with_the_bind_inside_pass(bound, tmp_path):
    os.symlink(bound, tmp_path / "link")
    assert check(tmp_path / "link") == []
    inner = tmp_path / "tree" / "out"
    (inner / "rtl").mkdir(parents=True)
    (inner / "rtl/c.sv").write_text("")
    write(inner, [inner / "rtl/c.sv"], [tmp_path / "tree/rtl/leaf.sv"], [])
    assert check(inner) == []


def test_a_similar_folder_name_is_not_inside(bound, tmp_path):
    shutil.copytree(bound, tmp_path / "bound2")
    r = tmp_path / "bound2"
    (r / "bind_report.json").write_text((r / "bind_report.json").read_text().replace(str(bound) + "/", str(r) + "/"))
    (r / "bind.f").write_text((r / "bind.f").read_text().replace(str(bound) + "/", str(r) + "/"))
    assert len(check(bound)) == 0 and check(r) == []
    write(bound, [r / "rtl/cells.sv"], [], [])
    assert len(check(bound)) == 2


def test_verify_stops_before_reading_anything(bound, tmp_path, monkeypatch, capsys):
    from types import SimpleNamespace
    c = tmp_path / "copy"
    shutil.copytree(bound, c)
    (c / "bind_sinks.json").write_text("{}")
    monkeypatch.setattr(V, "load_plan", lambda p: dict(asbuilt={}, die=dict(name="x")))
    monkeypatch.setattr(V, "require_declared", lambda *a: None)
    monkeypatch.setattr(V.E, "run_yosys", lambda *a: pytest.fail("the original was read"))
    assert V.cmd_verify(SimpleNamespace(plan="p.json", out=str(c), mem=4, asbuilt=None)) == 2
    assert "nothing was verified" in capsys.readouterr().out and not (c / "verify").exists()
