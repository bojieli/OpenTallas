"""OT_TAP_OFFSET_FILE (tap_offset_file.py): unset = the plan itself; set = the one type's row from the released table; every refusal; old offsets in a kit file."""
import copy
import hashlib
import json
import pytest
import gen_phys as G
import tap_offset_file as T

OLD = {"clk": {"TT": 18.0, "FF": 16.1, "tol": 25.9}, "clk_t1": {"TT": 2.2, "FF": 4.9, "tol": 25.9}, "clk_c0": {"TT": 12.3, "FF": 11.1, "tol": 10.1}}
NEW = {"clk": {"TT": 18.2, "FF": 12.6, "tol": 10.0}, "clk_t1": {"TT": -7.0, "FF": -3.5, "tol": 10.0}, "clk_c0": {"TT": 4.3, "FF": 5.4, "tol": 10.0}}


class Kit:
    """a plan, a table with its release file, and the setting"""
    def __init__(self, tmp_path, new=None, plans=None, table_sha=None):
        self.raw = {"clock": {"tap_offset": {"per_port_ps": {"t": copy.deepcopy(OLD), "u": copy.deepcopy(OLD)}}, "seam_hold": {"sender_ps": 0, "seam_ps": 40}},
                    "partition_types": {"t": {}, "u": {}}}
        self.plan = tmp_path / "plan.json"; self.plan.write_text(json.dumps(self.raw))
        self.table = tmp_path / "off.json"; self.table.write_text(json.dumps({"per_port_ps": {"t": NEW if new is None else new, "u": NEW}}))
        self.sha = hashlib.sha256(self.table.read_bytes()).hexdigest(); p = hashlib.sha256(self.plan.read_bytes()).hexdigest()
        (tmp_path / "off.release.json").write_text(json.dumps({"table": table_sha or self.sha, "plans": plans or {p: "plan"}, "delay_cells": "d" * 64,
                                                               "spine": {"topology": "x", "feed": "e" * 64, "region_map": "f" * 64}}))
        self.env = {"OT_TAP_OFFSET_FILE": f"{self.table}:{self.sha}"}

    def apply(self, types=("t",), env=None):
        return T.apply(self.raw, types, self.plan, env or self.env)


@pytest.mark.parametrize("env", [{}, {"OT_TAP_OFFSET_FILE": ""}])
def test_unset_is_the_plan_itself(tmp_path, env):
    k = Kit(tmp_path)
    raw, rec = T.apply(k.raw, None, k.plan, env)
    assert raw is k.raw and rec is None


def test_only_the_generated_type_is_replaced(tmp_path):
    k = Kit(tmp_path); before = copy.deepcopy(k.raw)
    raw, rec = k.apply()
    assert raw["clock"]["tap_offset"]["per_port_ps"] == {"t": NEW, "u": OLD} and k.raw == before
    assert (rec["table_sha256"], rec["taps"], rec["taps_changed"]) == (k.sha, 3, 3)
    assert rec["largest_change_ps"] == {"TT": {"ps": 9.2, "tap": "clk_t1"}, "FF": {"ps": 8.4, "tap": "clk_t1"}}


def test_missing_extra_empty_or_bad_tap_stops(tmp_path):
    for i, (new, why) in enumerate([({k: v for k, v in NEW.items() if k != "clk_t1"}, "1 missing"), (dict(NEW, clk_t2=NEW["clk"]), "1 extra"),
                                    (dict(NEW, clk_t1={}), "clk_t1"), (dict(NEW, clk_t1=None), "clk_t1"), (dict(NEW, clk_t1=dict(NEW["clk"], TT=float("nan"))), "clk_t1"),
                                    (dict(NEW, clk_t1=dict(NEW["clk"], tol=-1)), "clk_t1"), ({}, "no row")]):
        d = tmp_path / str(i); d.mkdir()
        with pytest.raises(T.TapOffsetError, match=why):
            Kit(d, new).apply()


def test_wrong_table_sha_stops(tmp_path):
    k = Kit(tmp_path)
    with pytest.raises(T.TapOffsetError, match="differs from the named"):
        k.apply(env={"OT_TAP_OFFSET_FILE": f"{k.table}:{'0' * 64}"})
    with pytest.raises(T.TapOffsetError, match="refused by clock_table_release"):
        Kit(tmp_path, table_sha="0" * 64).apply()


def test_other_plan_or_no_release_file_stops(tmp_path):
    k = Kit(tmp_path, plans={"a" * 64: "another plan"})
    with pytest.raises(T.TapOffsetError, match="not among the compared plans"):
        k.apply()
    (tmp_path / "off.release.json").unlink()
    with pytest.raises(T.TapOffsetError, match="refused by clock_table_release"):
        k.apply()


@pytest.mark.parametrize("types", [None, (), ("t", "u"), ("v",)])
def test_exactly_one_type_with_a_row(tmp_path, types):
    with pytest.raises(T.TapOffsetError):
        Kit(tmp_path).apply(types)


@pytest.mark.parametrize("text", ["off.json", "/a/off.json", "/a/off.json:12", "/a b.json:" + "0" * 64])
def test_bad_setting_stops(tmp_path, text):
    with pytest.raises(T.TapOffsetError):
        Kit(tmp_path).apply(env={"OT_TAP_OFFSET_FILE": text})


def _kit(d, tt=NEW, ff=NEW, other=NEW, lint=NEW):
    d.mkdir()
    def lines(tab, c):
        return "".join(f"set_clock_latency -source -early -clock clk {r[c] - r['tol']:.4f} [get_ports {{{n}}}]\nset_clock_latency -source -late -clock clk {r[c] + r['tol']:.4f} [get_ports {{{n}}}]\n"
                       for n, r in tab.items())
    (d / "constraint.sdc").write_text("set_clock_latency -source -clock clk -0.0000 [get_ports clk_c0]\n" + lines(tt, "TT"))
    (d / "core_taps_ff.sdc").write_text(lines(ff, "FF"))
    (d / "pre_cts.tcl").write_text("set_clock_latency -source -early -clock clk 0.0000 [get_ports {clk clk_t1}]\n" + lines(other, "TT"))
    (d / "sdc_lint.json").write_text(json.dumps({"tap_offset_ps": {n: [r["TT"] - r["tol"], r["TT"] + r["tol"]] for n, r in lint.items()}}))
    return d


def test_kit_with_the_table_everywhere_passes_and_is_recorded(tmp_path):
    _raw, rec = Kit(tmp_path).apply(); d = _kit(tmp_path / "k")
    assert T.verify_kit(d, NEW, rec, "{:.4f}".format) == ["constraint.sdc", "core_taps_ff.sdc", "pre_cts.tcl"]
    r = json.loads((d / T.RECORD).read_text())
    assert (r["table_sha256"], r["taps_changed"]) == (rec["table_sha256"], 3) and "old" not in r


@pytest.mark.parametrize("which,name", [("tt", "constraint.sdc"), ("ff", "core_taps_ff.sdc"), ("other", "pre_cts.tcl"), ("lint", "sdc_lint.json")])
def test_one_old_tap_in_any_file_stops(tmp_path, which, name):
    _raw, rec = Kit(tmp_path).apply(); d = _kit(tmp_path / "k", **{which: dict(NEW, clk_t1=OLD["clk_t1"])})
    with pytest.raises(T.TapOffsetError, match=name):
        T.verify_kit(d, NEW, rec, "{:.4f}".format)
    assert not (d / T.RECORD).exists()


def test_gen_phys_reads_the_replaced_row(tmp_path, monkeypatch):
    """tap_offset_table is the one reader of the row in gen_phys: with the replaced plan it returns the table"""
    raw, _rec = Kit(tmp_path).apply()
    monkeypatch.setattr(G, "_tap_offset_rows", lambda P, tn, tab: {n: (dict(v), dict(v)) for n, v in tab.items()})
    P = type("P", (), dict(clock=raw["clock"]))()
    assert G.tap_offset_table(P, "t") == NEW and G.tap_offset_table(P, "u") == OLD


@pytest.mark.parametrize("table", [OLD, dict(NEW, clk_t1=OLD["clk_t1"]), {k: v for k, v in NEW.items() if k != "clk_t1"}, {}])
def test_generator_that_kept_the_plan_row_stops(tmp_path, monkeypatch, table):
    """P built from the untouched plan while the setting is on: the kit agrees with P, so only the file's own row shows it"""
    k = Kit(tmp_path); _raw, rec = k.apply(); d = _kit(tmp_path / "k", tt=table, ff=table, other=table, lint=table)
    monkeypatch.setattr(G, "_tap_offset_rows", lambda P, tn, tab: {n: (dict(v), dict(v)) for n, v in tab.items()})
    k.raw["clock"]["tap_offset"]["per_port_ps"]["t"] = table
    P = type("P", (), dict(clock=k.raw["clock"]))()
    with pytest.raises(T.TapOffsetError, match="did not use the file's row"):
        T.verify_kit(d, G.tap_offset_table(P, "t"), rec, "{:.4f}".format)
    assert not (d / T.RECORD).exists()
