"""TAPROW-SOURCE: a clock row says measured or filled; an estimate is listed in the kit SDC and never signed."""
import copy
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gen_phys as G  # noqa: E402
import signoff as SO  # noqa: E402
import tap_offset_cover as TC  # noqa: E402

M = "measured:0123456789ab:nominal"


class Plan:
    def __init__(self, tab):
        self.clock = dict(tap_offset=dict(per_port_ps=tab))


def row(src=None):
    return dict(TT=1.0, FF=2.0, tol=10.0, **({"src": src} if src else {}))


@pytest.fixture
def ports(monkeypatch):
    """type t: grid taps clk, clk_t1 and the core tap clk_c0"""
    monkeypatch.setattr(G, "tap_window_ports", lambda P, tn: [("clk", ["clk", "clk_t1"])])
    monkeypatch.setattr(G, "core_tap_rows", lambda P, tn, c: [("clk_c0", "u", "clk", 0.0, 250.0)])
    monkeypatch.setattr(G, "_TW_NOTED", set())


def note(tab):
    return G.tap_source_note(Plan(tab), "t")


def signed(sdc):
    rec = dict(verdict="SIGNED", reasons=[], local_verdict="SIGNED", release_qualified=True)
    c = SO.tap_source_record(sdc)
    if c is not None:
        rec["tap_sources"] = c
    return SO.tap_source_guard(rec)


def test_plan_without_sources_is_unchanged(ports, capsys):
    assert note(dict(t={p: row() for p in ("clk", "clk_t1", "clk_c0")})) == ""
    assert capsys.readouterr().err == ""
    assert SO.tap_source_record("create_clock -name clk\n") is None
    assert signed("create_clock -name clk\n")["verdict"] == "SIGNED"


def test_all_measured_signs(ports, capsys):
    s = note(dict(t={p: row(M) for p in ("clk", "clk_t1", "clk_c0")}))
    assert s == "# TAPROW-SOURCE t: measured 3 filled 0 unknown 0 missing 0\n"
    assert capsys.readouterr().err == ""
    assert signed("a\n" + s + "b\n")["verdict"] == "SIGNED"


@pytest.mark.parametrize("change, count", [
    ({"clk_t1": row("filled")}, "measured 2 filled 1 unknown 0 missing 0"),
    ({"clk_t1": row()}, "measured 2 filled 0 unknown 1 missing 0"),
    ({"clk_c0": None}, "measured 2 filled 0 unknown 0 missing 1"),          # the core tap without a row (110 of them in KV n30t4)
])
def test_one_estimate_is_listed_and_not_signed(ports, capsys, change, count):
    tab = {p: row(M) for p in ("clk", "clk_t1", "clk_c0")}
    tab.update(change)
    s = note(dict(t={k: v for k, v in tab.items() if v}))
    assert count in s
    assert "WARN TAPROW-SOURCE t: 1 of 3" in capsys.readouterr().err
    r = signed(s)
    assert r["verdict"] == r["local_verdict"] == "NOT SIGNED" and r["release_qualified"] is False
    assert r["reasons"][0].startswith("tap_sources: FAIL 1 clock taps of t")


def test_type_without_a_table_in_a_plan_with_sources(ports):
    s = note(dict(other=dict(clk=row(M))))
    assert "missing 3" in s and signed(s)["verdict"] == "NOT SIGNED"


def test_damaged_line_is_not_signed():
    assert signed("# TAPROW-SOURCE t: measured 3\n")["verdict"] == "NOT SIGNED"


def test_schema_takes_the_field_and_nothing_else():
    jsonschema = pytest.importorskip("jsonschema")
    import schema as S
    s = S.SCHEMA["properties"]["clock"]["properties"]["tap_offset"]
    for r, ok in ((row(), 1), (row(M), 1), (row("filled"), 1), (row("measured"), 0), (row("measured:0123:nominal"), 0), (dict(row(), x=1), 0)):
        assert (not list(jsonschema.Draft202012Validator(s).iter_errors(dict(per_port_ps=dict(t=dict(clk=r)))))) == bool(ok), r


def test_fill_marks_its_rows_only_in_a_plan_with_sources(monkeypatch):
    xy = {f"clk_t{i}": (100.0 * i, 0.0) for i in range(6)}
    monkeypatch.setattr(TC.S, "Plan", lambda raw, path=None: None)
    monkeypatch.setattr(TC, "type_ports", lambda P, raw, tn: (xy, set(), None))
    base = dict(clock=dict(tap_offset=dict(per_port_ps=dict(t={p: row() for p in list(xy)[:5]}))), partition_types=dict(t={}))
    for src in (None, M):
        raw = copy.deepcopy(base)
        if src:
            for v in raw["clock"]["tap_offset"]["per_port_ps"]["t"].values():
                v["src"] = src
        TC.fill(raw)
        got = raw["clock"]["tap_offset"]["per_port_ps"]["t"]["clk_t5"]
        assert got.get("src") == ("filled" if src else None), json.dumps(got)


def test_link_landing_store_has_its_exact_size(tmp_path):
    (tmp_path / "a.sv").write_text("module ot_qwen_slot_land #(\n) ();\nendmodule\n")
    assert G.declared_flop_mem_bits(tmp_path) == 16 * 548
