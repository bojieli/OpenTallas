"""GEOM-STATION-IN-CORE covers the START relay flops (12-26): a stage inside a hard core of its own type is refused, new ones only when a baseline plan is given;
local resets, landing pins and collector tree relays inside a core are listed as WARN GEOM-LISTED-IN-CORE and never refused."""
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import bind_gate_scope as GSC  # noqa: E402
import plan_gate_pre as G  # noqa: E402

CORE = {"inst": "u_c", "origin_um": [100.0, 100.0], "outline_um": [50.0, 50.0]}
IN, EDGE, OUT = [120.0, 130.0], [100.0, 130.0], [90.0, 130.0]


def plan(tmp, clock, name="p.json", **t):
    f = Path(tmp) / name
    f.write_text(json.dumps({"die": "x", "partition_types": {"ty": dict({"clock": clock, "hard_cores": [CORE]}, **t)}}))
    return f


def fails(p, **k):
    return [x for x in G.check_geom(p, **k) if x.startswith("FAIL")]


@pytest.mark.parametrize("sec", ["landing_reader_start", "landing_writer_start"])
@pytest.mark.parametrize("form", ["dict", "list", "bare", "trunk"])
def test_a_start_stage_in_a_core_is_refused(tmp_path, sec, form):
    def ck(xy):
        st = [{"xy_um": OUT}, {"xy_um": xy}]
        return {sec: {"dict": {"branches": {"b0": {"stages": st}}}, "list": {"branches": [{"name": "b0", "stages": st}]},
                      "bare": {"branches": {"b0": st}}, "trunk": {"stages": st}}[form]}
    x = fails(plan(tmp_path, ck(IN)))
    assert len(x) == 1 and x[0].startswith("FAIL GEOM-STATION-IN-CORE type ty: clock.") and f"{sec}.{'trunk' if form == 'trunk' else 'b0'}.stages[1]" in x[0]
    assert G.check_geom(plan(tmp_path, ck(EDGE))) == [] and G.check_geom(plan(tmp_path, ck(OUT))) == []


def test_a_stage_the_baseline_has_is_inherited_a_moved_one_is_not(tmp_path):
    ck = lambda xy: {"landing_reader_start": {"branches": {"b0": {"stages": [{"xy_um": xy}]}}}}  # noqa: E731
    base = plan(tmp_path, ck(IN), "base.json")
    assert fails(plan(tmp_path, ck(IN)), baseline=base) == []
    assert len(fails(plan(tmp_path, ck([121.0, 130.0])), baseline=base)) == 1


@pytest.mark.parametrize("cls, clock", [
    ("landing_local_resets", {"landing_local_resets": [{"name": "k2", "xy_um": IN}, {"name": "k3", "xy_um": OUT}]}),
    ("landing_contract.pins", {"landing_contract": {"pins": [{"name": "fclk_in_a", "xy_um": IN}, {"name": "b", "xy_um": EDGE}]}}),
    ("collector_tree.relays", {"landing_contract": {"collector_tree": {"relays": [{"q": "rst_rl_1", "xy": IN}, {"q": "rst_rl_2", "xy": OUT}]}}})])
def test_the_other_places_are_listed_and_not_refused(tmp_path, cls, clock):
    x = G.check_geom(plan(tmp_path, clock))
    w = [z for z in x if "GEOM-LISTED-IN-CORE" in z]
    assert len(w) == 1 and w[0].startswith(f"WARN GEOM-LISTED-IN-CORE type ty: 1 {cls} inside") and "u_c" in w[0]
    assert not [z for z in x if z.startswith("FAIL")] and x[0].startswith("LIST GEOM-MODE")


REAL = json.loads("".join((
    '{"source":"S81 plan 9c1da6194db1, type ot_s81sl_leaf__t1 (row held 26 Dec): START stages and the cores they touch","outline_um":[1512.0,1356',
    '.48],"hard_cores":[{"inst":"u_lf.u_vp.g_ln[10].u_l","origin_um":[1036.8,99.36],"outline_um":[114.48,114.48]},{"inst":"u_lf.u_vp.g_ln[12].u_l',
    '","origin_um":[1334.88,1114.56],"outline_um":[114.48,114.48]},{"inst":"u_lf.u_vp.g_ln[13].u_l","origin_um":[1334.88,583.2],"outline_um":[114',
    '.48,114.48]}],"clock":{"landing_reader_start":{"branches":{"ft0_i":{"stages":[{"xy_um":[1436.28,138.912]},{"xy_um":[1430.88,149.712]},{"xy_u',
    'm":[1432.08,137.262]},{"xy_um":[1432.08,137.262]}]},"ft10_i":{"stages":[{"xy_um":[1119.267,138.912]},{"xy_um":[807.655,138.912]},{"xy_um":[5',
    '66.914,68.04]},{"xy_um":[551.89,70.2]}]},"ft11_i":{"stages":[{"xy_um":[1119.267,138.912]},{"xy_um":[807.655,138.912]},{"xy_um":[566.914,68.0',
    '4]},{"xy_um":[570.13,70.2]}]},"ft12_i":{"stages":[{"xy_um":[1119.267,138.912]},{"xy_um":[807.655,138.912]},{"xy_um":[566.914,68.04]},{"xy_um',
    '":[601.33,39.96]}]},"ft1_i":{"stages":[{"xy_um":[1436.28,138.912]},{"xy_um":[1430.88,149.712]},{"xy_um":[1393.2,367.278]},{"xy_um":[1393.2,3',
    '67.278]}]},"ft2_i":{"stages":[{"xy_um":[1436.28,138.912]},{"xy_um":[1430.88,343.901]},{"xy_um":[1409.4,527.41]},{"xy_um":[1410.48,484.018]}]',
    '},"ft3_i":{"stages":[{"xy_um":[1436.28,138.912]},{"xy_um":[1430.88,343.901]},{"xy_um":[1409.4,527.41]},{"xy_um":[1408.32,527.602]}]},"ft7_i"',
    ':{"stages":[{"xy_um":[1097.015,138.912]},{"xy_um":[763.151,138.912]},{"xy_um":[499.618,68.58]},{"xy_um":[484.018,39.96]}]},"ft8_i":{"stages"',
    ':[{"xy_um":[1097.015,138.912]},{"xy_um":[763.151,138.912]},{"xy_um":[499.618,68.58]},{"xy_um":[515.218,71.28]}]},"ft9_i":{"stages":[{"xy_um"',
    ':[1119.267,138.912]},{"xy_um":[807.655,138.912]},{"xy_um":[566.914,68.04]},{"xy_um":[532.498,78.84]}]}}},"landing_writer_start":{"branches":',
    '{"ft13_o":{"stages":[{"xy_um":[1436.28,138.912]},{"xy_um":[1430.88,128.112]},{"xy_um":[1430.88,122.712]},{"xy_um":[1430.88,343.392]},{"xy_um',
    '":[1438.56,540.192]},{"xy_um":[1507.68,540.192]}]},"ft14_o":{"stages":[{"xy_um":[1436.28,138.912]},{"xy_um":[1430.88,399.864]},{"xy_um":[143',
    '0.88,617.616]},{"xy_um":[1430.88,902.328]},{"xy_um":[1438.56,1175.04]},{"xy_um":[1507.68,1129.184]}]},"ft15_o":{"stages":[{"xy_um":[1436.28,',
    '138.912]},{"xy_um":[1430.88,399.864]},{"xy_um":[1430.88,617.616]},{"xy_um":[1430.88,902.328]},{"xy_um":[1438.56,1175.04]},{"xy_um":[1507.68,',
    '1147.616]}]},"ft16_o":{"stages":[{"xy_um":[1436.28,138.912]},{"xy_um":[1430.88,399.864]},{"xy_um":[1430.88,617.616]},{"xy_um":[1430.88,902.3',
    '28]},{"xy_um":[1438.56,1175.04]},{"xy_um":[1507.68,1166.176]}]},"ft17_o":{"stages":[{"xy_um":[1436.28,138.912]},{"xy_um":[1430.88,399.864]},',
    '{"xy_um":[1430.88,617.616]},{"xy_um":[1430.88,902.328]},{"xy_um":[1438.56,1175.04]},{"xy_um":[1507.68,1184.352]}]},"ft18_o":{"stages":[{"xy_',
    'um":[1436.28,138.912]},{"xy_um":[1430.88,399.864]},{"xy_um":[1430.88,617.616]},{"xy_um":[1430.88,902.328]},{"xy_um":[1438.56,1175.04]},{"xy_',
    'um":[1507.68,1202.464]}]},"ft19_o":{"stages":[{"xy_um":[1436.28,138.912]},{"xy_um":[1430.88,399.864]},{"xy_um":[1430.88,617.616]},{"xy_um":[',
    '1430.88,902.328]},{"xy_um":[1438.56,1175.04]},{"xy_um":[1507.68,1220.896]}]},"ft4_o":{"stages":[{"xy_um":[1144.352,138.912]},{"xy_um":[857.8',
    '24,138.912]},{"xy_um":[571.296,138.912]},{"xy_um":[284.768,138.912]},{"xy_um":[132.832,4.32]},{"xy_um":[132.832,4.32]}]},"ft5_o":{"stages":[',
    '{"xy_um":[1436.28,138.912]},{"xy_um":[1133.2,138.912]},{"xy_um":[835.52,138.912]},{"xy_um":[537.84,138.912]},{"xy_um":[374.752,4.32]},{"xy_u',
    'm":[374.752,4.32]}]},"ft6_o":{"stages":[{"xy_um":[1436.28,138.912]},{"xy_um":[1430.88,128.112]},{"xy_um":[1430.88,122.712]},{"xy_um":[1259.9',
    '68,138.912]},{"xy_um":[1223.648,4.32]},{"xy_um":[1223.648,4.32]}]}}}}}',
)))


def test_the_held_leaf_t1_row_of_s81(tmp_path):
    f = tmp_path / "t1.json"
    f.write_text(json.dumps({"die": "s81", "partition_types": {"ot_s81sl_leaf__t1": REAL}}))
    x = fails(f)
    assert len(x) == 20 and sum("landing_reader_start" in z for z in x) == 6 and all("ot_s81sl_leaf__t1" in z for z in x)
    assert len({z.split(" at (")[1].split(")")[0] for z in x}) == 6


def built(monkeypatch, tmp, entries):
    (tmp / "b.json").write_text(json.dumps({"entries": entries}))
    monkeypatch.setattr(G, "START_BUILT", str(tmp / "b.json"))                                   # an absolute name wins over the tool's directory


def two_stages(xy=IN):
    return {"landing_reader_start": {"branches": {"b0": {"stages": [{"xy_um": IN}, {"xy_um": xy}]}}}}


def test_a_built_row_passes_only_with_its_own_sha_and_count(tmp_path, monkeypatch):
    p = plan(tmp_path, two_stages([121.0, 130.0]))
    row = json.loads(p.read_text())["partition_types"]["ty"]
    e = dict(type="ty", row_sha=G._canon_sha(row), registers=2, note="routed, longest hop 210 um")
    built(monkeypatch, tmp_path, [e])
    x = G.check_geom(p)
    assert fails(p) == [] and [z for z in x if z.startswith("WARN GEOM-START-BUILT type ty: 2 START") and "longest hop 210 um" in z]
    moved = plan(tmp_path, two_stages([122.0, 130.0]), "q.json")                                 # same type and count, one place changed
    assert len(fails(moved)) == 2 and [z for z in G.check_geom(moved) if "no exception" in z and e["row_sha"] in z]
    assert len(fails(plan(tmp_path, two_stages([121.0, 130.0]), "r.json", note="edited"))) == 2  # any other change of the row
    built(monkeypatch, tmp_path, [dict(e, registers=1)])
    assert len(fails(p)) == 2
    built(monkeypatch, tmp_path, [dict(e, type="other")])
    assert len(fails(p)) == 2


def test_a_built_entry_covers_start_registers_only(tmp_path, monkeypatch):
    p = plan(tmp_path, two_stages([121.0, 130.0]), internal_stations=[{"name": "s", "regs_um": [IN]}])
    built(monkeypatch, tmp_path, [dict(type="ty", row_sha=G._canon_sha(json.loads(p.read_text())["partition_types"]["ty"]), registers=2, note="n")])
    x = fails(p)
    assert len(x) == 1 and "_start" not in x[0]


@pytest.mark.parametrize("bad", [dict(note=" "), dict(registers=0), dict(registers=True), dict(row_sha=None)])
def test_a_broken_built_entry_is_named_and_gives_nothing(tmp_path, monkeypatch, bad):
    p = plan(tmp_path, two_stages())
    e = dict(type="ty", row_sha=G._canon_sha(json.loads(p.read_text())["partition_types"]["ty"]), registers=2, note="n")
    built(monkeypatch, tmp_path, [dict(e, **bad)])
    x = fails(p)
    assert "FAIL GEOM-START-BUILT type ty: entry 0" in x[0] and sum("GEOM-STATION-IN-CORE" in z for z in x) == 2


def two_types(tmp):
    """ta has a START register inside its core; tb shares a port with it; tc is far away"""
    ts = {n: dict(outline_um=[300, 300], module="m_" + n, hard_cores=[CORE], clock=two_stages() if n == "ta" else {}) for n in ("ta", "tb", "tc")}
    raw = dict(die="x", partition_types=ts, partitions=[dict(name="p" + n, type=n, origin_um=[x, 0]) for n, x in (("ta", 0), ("tb", 5000), ("tc", 9000))],
               ports=[dict(id="q", src=dict(part="pta", bus="o"), dst=dict(part="ptb", bus="i"))], lanes=[dict(id="l", ports=["q"])])
    f = Path(tmp) / "two.json"
    f.write_text(json.dumps(raw))
    return f, raw


@pytest.mark.parametrize("entries", [[], [dict(type="ta", registers=1)], [dict(type=["ta"])], ["ta"], [dict(registers=1)], [dict(type="gone")]])
@pytest.mark.parametrize("bound, stops", [("ta", True), ("tb", False), ("tc", False), (None, True)])
def test_a_register_in_a_core_stops_its_own_type_and_the_full_bind_only(tmp_path, monkeypatch, entries, bound, stops):
    built(monkeypatch, tmp_path, entries)
    p, raw = two_types(tmp_path)
    x = G.check_geom(p)                                                                          # the bind judges the whole plan and then takes its part
    keep, aside = (x, {}) if bound is None else GSC.Scope(raw, (bound,)).split(x)
    assert "tb" in GSC.Scope(raw, ("ta",)).why and "tc" not in GSC.Scope(raw, ("ta",)).why
    bad = [z for z in keep if z.startswith("FAIL")]
    assert bool(bad) is stops and all("type ta:" in z for z in bad)
    named = entries and isinstance(entries[0], dict) and entries[0].get("type") == "ta"
    assert sum("GEOM-STATION-IN-CORE" in z for z in bad) == (2 if stops else 0) and sum("GEOM-START-BUILT" in z for z in bad) == (1 if stops and named else 0)
    if not stops:
        assert set(aside) == {"ta"} and all("NOT JUDGED HERE (ta, not bound; it lies inside" in z for z in GSC.listing(aside))
    assert sum("GEOM-START-BUILT" in z for z in x) == (1 if entries else 0)                      # a broken entry is always named
    s = G.check_geom(p, scope={bound} if bound else None)                                        # the gate itself with --types
    assert bool([z for z in s if z.startswith("FAIL")]) is stops


@pytest.mark.parametrize("text", ["{", "[]", '{"entries": 3}'])
def test_an_unreadable_list_exempts_nothing_and_stops_nobody_else(tmp_path, monkeypatch, text):
    built(monkeypatch, tmp_path, [])
    (tmp_path / "b.json").write_text(text)
    p, _ = two_types(tmp_path)
    x = G.check_geom(p)
    assert [z for z in x if z.startswith("WARN GEOM-START-BUILT b.json cannot be read")] and len(fails(p)) == 2 and fails(p, scope={"tb"}) == []


def test_the_shipped_list_is_well_formed():
    d = json.loads((Path(G.__file__).resolve().parent / G.START_BUILT).read_text())
    assert G.start_built({}, {})[1] == [] and len({(e["type"], e["row_sha"]) for e in d["entries"]}) == len(d["entries"])
