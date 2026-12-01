"""ASBUILT-SRC-PORTABLE-1129 (S81 formE r7, COORD): a reused ELAB's asbuilt_sources.json named s81-allfix-int/c9seal_tree, a tree
that exists only on intel1; on epyc8 TYPE_DEFINE_NOEFFECT read the missing LEP reader files as empty (15 false NOT_SELECTED,
KIT on intel1).  The record now names its tree root + content hashes; a missing path maps onto the bind tree only with the
recorded content, and an unreadable source fails loudly (TYPE_DEFINE_SOURCES_MISSING), never as a define verdict."""
import hashlib
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import bind_elab as E  # noqa: E402
import type_define_effect as TDE  # noqa: E402

LEAF = "module lep(input wire a, output wire y);\n`ifdef OT_LEP_X\n assign y = ~a;\n`else\n assign y = a;\n`endif\nendmodule\n"


def _tree(root, text=LEAF):
    f = root / "rtl" / "lib" / "lep.sv"
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(text)
    return f


def _rec(old_base, text=LEAF, sha=True):
    p = f"{old_base}/rtl/lib/lep.sv"
    rec = {"tops": [], "full": [], "lib": [p], "base": str(old_base)}
    if sha:
        rec["sha256"] = {p: hashlib.sha256(text.encode()).hexdigest()}
    return rec, p


def test_portable_maps_by_recorded_root_and_hash(tmp_path):
    new = tmp_path / "epyc8_tree"
    f = _tree(new)
    rec, p = _rec(tmp_path / "c9seal_tree")                      # the intel1-only root: absent here
    got, missing = E.portable_sources(rec, new, repo=tmp_path / "norepo")
    assert missing == [] and got["lib"] == [str(f)]
    # same path, other content: not the recorded source -> missing, not silently read
    _tree(new, LEAF.replace("~a", "a & a"))
    got, missing = E.portable_sources(rec, new, repo=tmp_path / "norepo")
    assert missing == [p]
    # an older record (no base / sha): the /rtl/ marker still maps it
    _tree(new)
    got, missing = E.portable_sources({"lib": [p]}, new, repo=tmp_path / "norepo")
    assert missing == [] and got["lib"] == [str(f)]
    # an existing path is kept as recorded
    rec2 = {"lib": [str(f)]}
    assert E.portable_sources(rec2, tmp_path / "x", repo=tmp_path / "norepo") == (rec2, [])


def test_load_sources_raises_on_unreadable(tmp_path):
    out = tmp_path / "out"
    out.mkdir()
    rec, p = _rec(tmp_path / "c9seal_tree")
    (out / "asbuilt_sources.json").write_text(json.dumps(rec))
    with pytest.raises(TDE.SourcesMissing) as ei:
        TDE.load_sources(out, tmp_path / "empty_tree")
    assert p in str(ei.value)


def test_bind_check_fails_loud_not_not_selected(tmp_path, monkeypatch):
    monkeypatch.delenv("OT_BIND_TYPE_DEFINES", raising=False)    # default warn mode: the missing source is still an ERROR
    out = tmp_path / "out"
    out.mkdir()
    plan = {"partition_types": {"lp": {"verilog_defines": ["OT_LEP_X"]}}}
    ab = {"top": "tdie"}
    rec, p = _rec(tmp_path / "c9seal_tree")
    (out / "asbuilt_sources.json").write_text(json.dumps(rec))
    new = tmp_path / "bind_tree"
    (new / "rtl").mkdir(parents=True)
    errs, warns = TDE.bind_check(plan, ab, out, new)
    assert len(errs) == 1 and errs[0].startswith("TYPE_DEFINE_SOURCES_MISSING") and p in errs[0]
    assert not any("NOT_SELECTED" in w or "DEAD" in w for w in warns)
    # the same tree content under this host's bind tree: mapped, classified KIT (no finding at all)
    _tree(new)
    assert TDE.bind_check(plan, ab, out, new) == ([], [])
