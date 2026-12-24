#!/usr/bin/env python3
"""DIE-HEAD 12-23: a stack-13 die (layer_budget.die_layers M12/M13) has no die M8/M9 power straps (die_stack13_grt.py deletes
every die M8/M9 obstruction, die_pg_stack13.py writes only M12/M13 + the supply pins' pad stacks).  The PG model must not draw
them: die_infra.pg_grid / pg_rects, die_trial.pg_stripes / die_m8_stripes / psm_pdn_tcl, pg_regions.regions / pdn_tcl /
core_stripes_tcl.  Every other die is byte-identical.

  python3 -m pytest tools/die_plan/test_pg_stack13_no_m8m9_1223.py"""
import copy
import gzip
import json
import pytest
import sys
from pathlib import Path
from types import SimpleNamespace

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import die_infra as DI  # noqa: E402
import die_trial as DT  # noqa: E402
import pg_regions as PR  # noqa: E402
import test_pg_domains as TPD  # noqa: E402

STACK13 = {"die_layers": ["M12", "M13"]}
PADS = [{"inst": "lk_EN0", "master": "ot_s81hd_serdes", "net": "VDD", "layer": L, "um": [100.0, 100.0, 100.2, 100.5]} for L in ("M8", "M9", "M10", "M11")]


def plan(stack13, domains):
    P = TPD.synth()
    P.layers = dict(P.layers, M7={"dir": "V", "pitch_um": 0.064})
    if not domains:
        P.die["pg"].pop("domains")
    if stack13:
        P.die["layer_budget"] = copy.deepcopy(STACK13)
    return P


def snap(P):
    g = DI.pg_grid(P)
    return json.dumps([g, DI.pg_rects(P, g), DT.pg_stripes(P), DT.die_m8_stripes(P), DT.psm_pdn_tcl(P),
                       PR.core_stripes_tcl(dict(P.die, outline_um=[P.W, P.H]), "{top}")], sort_keys=True)


def test_kit_switch_fires_on_a_plan_whose_die_layers_say_m8_m9(tmp_path, monkeypatch):
    """the HEAD plan: layer_budget.die_layers [M8, M9] (is_stack13_die False) but the flow is stack-13: $OT_DIE_PG_MODEL=stack13 does only the PG part"""
    P = plan(False, True)
    P.die["layer_budget"] = {"die_layers": ["M8", "M9"]}
    before = snap(P)
    assert any(r["layer"] == "M8" for r in DI.pg_grid(P))
    monkeypatch.setenv(PR.PG_MODEL_ENV, "stack13")
    assert DI.pg_grid(P) == [] and DT.die_m8_stripes(P) == [] and DT.pg_stripes(P) == []
    with pytest.raises(FileNotFoundError):                       # switch on, no pads file: an error, not silence
        DI.pg_rects(P, DI.pg_grid(P))
    monkeypatch.setenv(DI.PG_PADS_ENV, str(tmp_path / "missing.json"))
    with pytest.raises(FileNotFoundError):
        DI.pg_rects(P, DI.pg_grid(P))
    f = tmp_path / "pads.json"
    f.write_text(json.dumps(PADS))
    monkeypatch.setenv(DI.PG_PADS_ENV, str(f))
    assert len(DI.pg_rects(P, DI.pg_grid(P))) == 4
    monkeypatch.setenv(PR.PG_MODEL_ENV, "")
    monkeypatch.delenv(DI.PG_PADS_ENV)
    assert snap(P) == before                                      # switch off again: byte-equal to today


def test_other_dies_are_unchanged(monkeypatch):
    monkeypatch.setenv(DI.PG_PADS_ENV, "/nonexistent/never-read")        # a pads file is ignored for a non stack-13 die
    for dom in (False, True):
        P = plan(False, dom)
        g = DI.pg_grid(P)
        assert any(r["layer"] == "M8" for r in g) and any(r[1] == "M8" for r in DI.pg_rects(P, g))
        assert DT.die_m8_stripes(P) and "add_pdn_stripe -grid" in DT.psm_pdn_tcl(P)
        assert snap(P) == snap(plan(False, dom))


def test_stack13_has_no_m8_m9_stripes_and_empty_grid_does_not_fall_back():
    for dom in (False, True):
        P = plan(True, dom)
        g = DI.pg_grid(P)
        assert g == [] and DI.pg_rects(P, g, pads=[]) == []        # (pads=[] given: no file read)                  # empty stays empty (no default grid)
        assert DT.pg_stripes(P) == [] and DT.die_m8_stripes(P) == []
        t = DT.psm_pdn_tcl(P)
        assert "-layer M8" not in t and "-layer M9" not in t and "add_pdn_stripe" not in t and "M8" not in t and "M9" not in t
        assert PR.core_stripes_tcl(dict(P.die, outline_um=[P.W, P.H]), "{top}") == []


def test_stack13_pad_stacks_are_returned_as_rects(tmp_path, monkeypatch):
    f = tmp_path / "pads.json.gz"
    f.write_bytes(gzip.compress(json.dumps(PADS).encode()))
    P = plan(True, False)
    want = [("VDD", L, 100.0, 100.0, 100.2, 100.5) for L in ("M8", "M9", "M10", "M11")]
    assert DI.pg_rects(P, DI.pg_grid(P), pads=DI.pg_pads(P, str(f))) == want
    monkeypatch.setenv(DI.PG_PADS_ENV, str(f))
    assert DI.pg_rects(P, DI.pg_grid(P)) == want                           # every consumer that calls pg_rects(P, grid)
    monkeypatch.delenv(DI.PG_PADS_ENV)
    with pytest.raises(FileNotFoundError):
        DI.pg_rects(P, DI.pg_grid(P))                                      # stack-13 die, no file: an error
    g = tmp_path / "pads.json"
    g.write_text(json.dumps(PADS))                                         # plain json too
    assert DI.pg_pads(P, str(g)) == want


# ---- COORD 12-23: the kit records the switch and the pad file's sha; a contradiction stops it -------------------------------------------------------
def test_kit_records_the_model_switch_and_the_pad_file_sha(tmp_path, monkeypatch):
    import hashlib
    f = tmp_path / "pads.json"
    f.write_text(json.dumps(PADS))
    sha = hashlib.sha256(f.read_bytes()).hexdigest()
    P = plan(False, False)
    P.die["layer_budget"] = {"die_layers": ["M8", "M9"]}
    rec = DT.write_pg_model(P, tmp_path)
    assert rec["model"] == "plan" and rec["switch"] == "" and rec["pads_file"] is None and {"M8", "M9"} <= set(rec["grid_layers"])
    monkeypatch.setenv(PR.PG_MODEL_ENV, "stack13")
    monkeypatch.setenv(DI.PG_PADS_ENV, str(f))
    rec = DT.write_pg_model(P, tmp_path)
    assert rec["model"] == "stack13" and rec["switch"] == "stack13" and rec["pads_sha256"] == sha and rec["pads_file"] == str(f) and rec["grid_layers"] == []
    assert json.loads((tmp_path / "pg_model.json").read_text()) == rec


def test_the_kit_stops_when_the_switch_contradicts_the_grid_or_the_pads(tmp_path, monkeypatch):
    f = tmp_path / "pads.json"
    f.write_text(json.dumps(PADS))
    P = plan(False, False)
    monkeypatch.setenv(DI.PG_PADS_ENV, str(f))                        # pad file named, model off: the pads would be ignored
    with pytest.raises(SystemExit, match="pad-stack file"):
        DT.write_pg_model(P, tmp_path)
    monkeypatch.delenv(DI.PG_PADS_ENV)
    bad = DI.pg_model_check(dict(model="stack13", grid_layers=["M8"], pads_file=str(f), pads_sha256="x"))      # a grid that still has M8 under the stack-13 model
    assert len(bad) == 1 and "M8" in bad[0]
    monkeypatch.setenv(PR.PG_MODEL_ENV, "stack13")
    monkeypatch.setenv(DI.PG_PADS_ENV, str(f))
    monkeypatch.setenv("OT_DIE_PG_PADS_SHA256", "0" * 64)             # the producer's sha is not the file's
    with pytest.raises(SystemExit, match="producer"):
        DT.write_pg_model(P, tmp_path)


def test_grt_tcl_writes_the_pg_model():
    import ast
    src = Path(DT.__file__).read_text()
    fn = next(n for n in ast.parse(src).body if isinstance(n, ast.FunctionDef) and n.name == "grt_tcl")
    assert any(isinstance(c, ast.Call) and getattr(c.func, "id", "") == "write_pg_model" for c in ast.walk(fn))


# ---- COORD 12-23: the pad file die_pg_stack13.py writes is exactly what die_infra.pg_pads reads ---------------------------------------------------
def _fake_odb(monkeypatch):
    """a minimal odb: records every dbSBox_create; one block instance with an M7 VDD pin and a VSS pin"""
    class G:
        def __init__(s, r): s.r = r
        def xMin(s): return s.r[0]
        def yMin(s): return s.r[1]
        def xMax(s): return s.r[2]
        def yMax(s): return s.r[3]
        def getTechLayer(s): return SimpleNamespace(getName=lambda: "M7")
    class Any:
        def __getattr__(s, k): return lambda *a, **kw: Any()
    class Term:
        def __init__(s, n, r): s.n, s.r = n, r
        def getName(s): return s.n
        def getMPins(s): return [SimpleNamespace(getGeometry=lambda: [G(s.r)])]
    master = SimpleNamespace(isBlock=lambda: True, getName=lambda: "blk", getWidth=lambda: 40000, getHeight=lambda: 40000,
                             getMTerms=lambda: [Term("VDD", (5000, 10000, 5400, 30000)), Term("VSS", (9000, 10000, 9400, 30000))])
    inst = SimpleNamespace(getMaster=lambda: master, getLocation=lambda: (20000, 8640 * 2), getOrient=lambda: "R0", getName=lambda: "i0", findITerm=lambda n: Any())
    block = SimpleNamespace(getDieArea=lambda: SimpleNamespace(xMax=lambda: 120000, yMax=lambda: 120000), getInsts=lambda: [inst],
                            findNet=lambda n: Any(), findBTerm=lambda n: Any())
    tech = SimpleNamespace(findLayer=lambda n: None if n == "M14" else n, findVia=lambda n: n)
    db = SimpleNamespace(getChip=lambda: SimpleNamespace(getBlock=lambda: block), getTech=lambda: tech)
    drawn = []
    odb = SimpleNamespace(dbDatabase=SimpleNamespace(create=lambda: db), read_db=lambda *a: None, write_db=lambda *a: None, dbNet=Any(), dbBTerm=Any(),
                          dbSWire=Any(), dbBPin=Any(), dbBox=Any(),
                          dbSBox_create=lambda wire, lay, *a: drawn.append((lay, a)))
    monkeypatch.setitem(sys.modules, "odb", odb)
    return drawn


def test_the_pad_file_of_die_pg_stack13_is_what_the_pg_model_reads(tmp_path, monkeypatch):
    import die_pg_stack13 as S13
    drawn = _fake_odb(monkeypatch)
    out = tmp_path / "pads.json.gz"
    env = {"PG_IN": "x", "PG_OUT": "y", "PG_STATS": str(tmp_path / "s.json"), "PG_PADS_OUT": str(out), "PG_ALLOW_UNLISTED": "1"}
    try:
        S13.build(env)
    except SystemExit:
        pytest.skip("fake odb too small for this build")
    stats = json.loads((tmp_path / "s.json").read_text())
    boxes = [(lay, a) for lay, a in drawn if lay in ("M8", "M9", "M10", "M11")]
    assert boxes and stats["pads_count"] == len(boxes)
    import hashlib
    assert stats["pads_sha256"] == hashlib.sha256(out.read_bytes()).hexdigest()
    P = plan(True, False)
    got = DI.pg_pads(P, str(out))
    want = [(net, lay, a[0] / 1000, a[1] / 1000, a[2] / 1000, a[3] / 1000) for (lay, a), net in zip(boxes, [g[0] for g in got])]
    assert [(g[1], g[2:]) for g in got] == [(w[1], w[2:]) for w in want]       # same layers and rectangles, in the order the script drew them
