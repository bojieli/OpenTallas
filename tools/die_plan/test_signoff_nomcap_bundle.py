"""A kit made from a tool tree without nomcap_libs is refused when it is made, not at sign-off after the route."""
import shutil

import pytest

import signoff as S


def tree(tmp_path, with_libs):
    src = tmp_path / "tree" / "tools" / "die_plan"
    shutil.copytree(S.HERE, src, ignore=shutil.ignore_patterns("nomcap_libs", "__pycache__", "test_*", "cores", "*.odb"))
    shutil.copytree(S.HERE.parents[1] / "physical" / "common_flow", tmp_path / "tree" / "physical" / "common_flow",
                    ignore=shutil.ignore_patterns("__pycache__"))
    if with_libs:
        shutil.copytree(S.HERE / "nomcap_libs", src / "nomcap_libs")
    return src


def test_a_tool_tree_without_the_libraries_is_refused(tmp_path, monkeypatch):
    monkeypatch.delenv("OT_NOMCAP", raising=False)
    with pytest.raises(ValueError, match="nomcap_libs/MANIFEST.json is missing"):
        S.copy_signoff_bundle(tmp_path / "kit", source=tree(tmp_path, False))


def test_complete_tree_ships_them_and_stock_libraries_need_none(tmp_path, monkeypatch):
    monkeypatch.delenv("OT_NOMCAP", raising=False)
    S.copy_signoff_bundle(tmp_path / "kit", source=tree(tmp_path, True))
    assert (tmp_path / "kit" / "nomcap_libs" / "MANIFEST.json").is_file()
    monkeypatch.setenv("OT_NOMCAP", "0")
    S.copy_signoff_bundle(tmp_path / "kit2", source=tree(tmp_path / "b", False))
