"""KV-KT-E0 11-18: the ECTLK HXK parameter (ectlk_hxk.py) -- committed sources agree on ONE value (19 = R 4 re-harden, ECTLK-REHARDEN 12-06), --set rewrites all six."""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent


def _mod():
    s = importlib.util.spec_from_file_location("ectlk_hxk", HERE / "ectlk_hxk.py")
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


def test_committed_sources_agree_at_the_views_of_record():
    m = _mod()
    v = m.values()
    assert set(v) == set(m.MODS) | {"CORE_HXK"}
    assert 13 <= m.one(v) <= 31   # one value; the signed 11-16 views are 13, the R=4 re-harden is 19


def test_rewrite_moves_every_default_and_the_guard():
    m = _mod()
    cur = m.one(m.values())
    new = 15 if cur != 15 else 17
    cols, wrap = m.rewrite(m.COLS.read_text(), m.WRAP.read_text(), new)
    assert m.one(m.values(cols, wrap)) == new
    back = m.rewrite(cols, wrap, cur)
    assert back == (m.COLS.read_text(), m.WRAP.read_text())


def test_a_partial_edit_fails_closed():
    m = _mod()
    cur = m.one(m.values())
    cols = m.COLS.read_text().replace(f"parameter integer HXK = {cur}) (", f"parameter integer HXK = {cur + 2}) (", 1)
    try:
        m.one(m.values(cols, m.WRAP.read_text()))
    except ValueError as e:
        assert "disagree" in str(e)
    else:
        raise AssertionError("mixed HXK defaults accepted")
