"""tap_reach_fix.py (C-TAP-REACH): static check + default-off plan flag generator."""
import copy
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "autopilot"))
import reach_fix as RF  # noqa: E402
import tap_reach_fix as TR  # noqa: E402

EX = json.loads((HERE / "examples" / "tiny_plan.json").read_text())


def _plan(tmp_path, raw, name="plan.json"):
    p = tmp_path / name
    p.write_text(json.dumps(raw))
    return p


def _measure(raw, path, tn="mid"):
    P = RF.plan_obj(raw, path)
    RF._reset_caches(P)
    return TR.measure(P, tn, TR.RADIUS_UM, RF)[0]


def test_check_reports_seats_beyond_radius(tmp_path):
    path = _plan(tmp_path, EX)
    row = _measure(copy.deepcopy(EX), path)
    assert row["over"] > 0 and row["c1_max_um"] > TR.RADIUS_UM
    assert row["over220"] <= row["over"] and row["over300"] <= row["over220"]
    lines = TR.findings(copy.deepcopy(EX), str(path))
    assert any(l.startswith("WARN ADV-TAP-REACH mid:") for l in lines), lines


def test_flag_absent_is_byte_identical(tmp_path):
    raw = copy.deepcopy(EX)
    path = _plan(tmp_path, raw)
    before = json.dumps(raw, sort_keys=True)
    selected, report = TR.derive(raw, path, tmp_path)
    assert (selected, report) == ([], {})
    assert json.dumps(raw, sort_keys=True) == before
    raw[TR.FLAG] = {"enable": 0}
    assert TR.derive(raw, path, tmp_path) == ([], {})


def test_flag_adds_taps_and_every_seat_inside_radius(tmp_path):
    raw = copy.deepcopy(EX)
    raw[TR.FLAG] = {"enable": 1}
    path = _plan(tmp_path, raw)
    selected, report = TR.derive(raw, path, tmp_path)
    assert "mid" in selected and report["mid"]["status"] == "derive", report
    ck = raw["partition_types"]["mid"]["clock"]
    assert ck["tap_mode"] == "grid+explicit" and ck["added_taps"]
    after = _measure(raw, path)
    assert after["over"] == 0 and after["c1_max_um"] <= TR.RADIUS_UM, after
    assert report["mid"]["after"]["over"] < report["mid"]["before"]["over"]
    # original table untouched: new taps are appended after the existing grid taps
    import schema as S
    base = [n for n, _x, _y in S.tap_grid(RF.plan_obj(copy.deepcopy(EX), path), "mid")]
    now = [n for n, _x, _y in S.tap_grid(RF.plan_obj(raw, path), "mid")]
    assert now[:len(base)] == base and len(now) > len(base)


def test_idempotent(tmp_path):
    raw = copy.deepcopy(EX)
    raw[TR.FLAG] = {"enable": 1}
    path = _plan(tmp_path, raw)
    TR.derive(raw, path, tmp_path)
    once = json.dumps(raw, sort_keys=True)
    selected, _ = TR.derive(raw, path, tmp_path)
    assert selected == [] and json.dumps(raw, sort_keys=True) == once


def test_types_regex_scopes_the_generator(tmp_path):
    raw = copy.deepcopy(EX)
    raw[TR.FLAG] = {"enable": 1, "types": "^nomatch$"}
    path = _plan(tmp_path, raw)
    before = json.dumps(raw, sort_keys=True)
    assert TR.derive(raw, path, tmp_path) == ([], {})
    assert json.dumps(raw, sort_keys=True) == before


def test_registered_as_plan_advisory_check():
    import plan_advisory as PA
    assert ("TAP-REACH", "tap_reach_fix") in PA.CHECKS and callable(TR.findings)


def test_parallel_jobs_match_serial(tmp_path):
    a, b = copy.deepcopy(EX), copy.deepcopy(EX)
    a[TR.FLAG] = {"enable": 1}
    b[TR.FLAG] = {"enable": 1, "jobs": 2}
    pa, pb = _plan(tmp_path, a, "a.json"), _plan(tmp_path, b, "b.json")
    sa, _ = TR.derive(a, pa, tmp_path)
    sb, _ = TR.derive(b, pb, tmp_path)
    assert sa == sb and a["partition_types"] == b["partition_types"]


def test_distant_legal_site_is_not_a_fix(tmp_path, monkeypatch):
    import schema as S
    raw = copy.deepcopy(EX)
    raw[TR.FLAG] = {"enable": 1}
    path = _plan(tmp_path, raw)
    before = json.dumps(raw["partition_types"]["mid"], sort_keys=True)
    # every legal site is 600 um from the seats it should serve
    monkeypatch.setattr(S, "tap_clear", lambda t, x, y, *a, **k: (x + 600.0, y))
    selected, report = TR.derive(raw, path, tmp_path)
    assert selected == [] and report["mid"]["status"] in ("unchanged", "reverted: over-radius seats %s -> %s, max %s -> %s" % (
        report["mid"]["before"]["over"], report["mid"]["before"]["over"], report["mid"]["before"]["c1_max_um"],
        report["mid"]["before"]["c1_max_um"])) or report["mid"]["status"].startswith("reverted")
    assert json.dumps(raw["partition_types"]["mid"], sort_keys=True) == before


def test_span_stage_splits_wide_taps_and_is_opt_in(tmp_path):
    raw = copy.deepcopy(EX)
    raw[TR.FLAG] = {"enable": 1}
    path = _plan(tmp_path, raw)
    TR.derive(raw, path, tmp_path)
    reach_only = copy.deepcopy(raw)
    m0 = _measure(raw, path)
    raw2 = copy.deepcopy(reach_only)
    raw2[TR.FLAG] = {"enable": 1, "span_um": 150}
    sel, rep = TR.derive(raw2, path, tmp_path)
    m1 = _measure(raw2, path)
    if m0["span_taps_over_300"] == 0 and TR.SPAN_UM == 300:
        pass
    # with a 150-um span limit the span stage must not leave more wide taps than before and must keep every seat in reach
    P = RF.plan_obj(raw2, path)
    RF._reset_caches(P)
    wide0 = TR.measure(RF.plan_obj(reach_only, path), "mid", TR.RADIUS_UM, RF, 150)[0]["span_taps_over_300"]
    wide1 = TR.measure(P, "mid", TR.RADIUS_UM, RF, 150)[0]["span_taps_over_300"]
    assert wide1 <= wide0 and m1["over"] == 0
    if sel:
        assert wide1 < wide0 and rep["mid"]["status"] == "derive"


def test_flag_is_in_the_schema_and_the_dump(tmp_path):
    import schema as S
    raw = copy.deepcopy(EX)
    raw[TR.FLAG] = {"enable": 1, "radius_um": 220, "span_um": 300, "rounds": 3, "jobs": 2, "types": "^mid$"}
    assert S.validate(raw) == []
    raw[TR.FLAG]["bogus"] = 1
    assert S.validate(raw)
    on_disk = json.loads((HERE / "die_plan.schema.json").read_text())
    assert "tap_reach" in on_disk["properties"]


def test_type_whose_reset_relays_move_is_reverted(tmp_path, monkeypatch):
    raw = copy.deepcopy(EX)
    raw[TR.FLAG] = {"enable": 1}
    path = _plan(tmp_path, raw)
    before = json.dumps(raw["partition_types"]["mid"], sort_keys=True)
    calls = []
    monkeypatch.setattr(TR, "_reset_sig", lambda P, tn: calls.append(1) or ([("rst_rl_0", float(len(calls)), 0.0)], None))
    selected, report = TR.derive(raw, path, tmp_path)
    assert selected == [] and report["mid"]["status"].startswith("reverted: the new taps move")
    assert json.dumps(raw["partition_types"]["mid"], sort_keys=True) == before


def test_row_form_only_sets_the_flag_and_is_idempotent(tmp_path):
    src = _plan(tmp_path, EX, "in.json")
    out, rep = tmp_path / "out.json", tmp_path / "rep.json"
    assert TR.main(["--row", str(src), str(out), str(rep), "--types", "^mid$", "--jobs", "2"]) == 0
    got = json.loads(out.read_text())
    assert got[TR.FLAG] == {"enable": 1, "types": "^mid$", "jobs": 2}
    assert {k: v for k, v in got.items() if k != TR.FLAG} == EX              # nothing else touched
    out2 = tmp_path / "out2.json"
    assert TR.main(["--row", str(out), str(out2), str(rep), "--span", "300"]) == 0
    assert json.loads(out2.read_text())[TR.FLAG] == {"enable": 1, "types": "^mid$", "jobs": 2, "span_um": 300.0}


def test_density_with_stored_added_taps_takes_the_append_path():
    assert TR.density_added({"tap_mode": "density", "added_taps": [{"name": "clk_t65", "xy": [1, 1]}]})
    assert not TR.density_added({"tap_mode": "density", "added_taps": []})
    assert not TR.density_added({"tap_mode": "density"})
    assert not TR.density_added({"tap_mode": "grid+explicit", "added_taps": [{"name": "clk_t5", "xy": [1, 1]}]})


def _arst_on(monkeypatch, site):
    """arst_n placed by the pin generator on `site`: the kv3_hgi_v5 case (arst_n (tap), clk_t156 (tap) on one M7 site)"""
    import gen_phys as GP
    orig = GP.tap_pins
    monkeypatch.setattr(GP, "tap_pins", lambda P, tn: list(orig(P, tn)) + ([("arst_n",) + tuple(site)] if tn == "mid" else []))


def _dups(raw, path):
    import pin_sites as PS
    P = RF.plan_obj(raw, path)
    RF._reset_caches(P)
    return PS.duplicates(P, "mid")


def _derived(tmp_path, cfg=None):
    raw = copy.deepcopy(EX)
    raw[TR.FLAG] = dict({"enable": 1}, **(cfg or {}))
    path = _plan(tmp_path, raw)
    _sel, rep = TR.derive(raw, path, tmp_path)
    return raw, path, rep


def test_new_tap_never_lands_on_an_occupied_pin_site(tmp_path, monkeypatch):
    raw0, path, rep0 = _derived(tmp_path)
    site = tuple(rep0["mid"]["added"][-1])                       # where the generator puts a tap when the site is free
    _arst_on(monkeypatch, site)
    assert [d[3] for d in _dups(raw0, path)], "fixture: the old answer must be a duplicate site"
    real = TR.occupied_pin_sites
    monkeypatch.setattr(TR, "occupied_pin_sites", lambda P, tn: ([], None))            # the code before the fix
    bad, path, _ = _derived(tmp_path)
    assert any("arst_n (tap)" in d[3] and any(n.startswith("clk") for n in d[3]) for d in _dups(bad, path))
    monkeypatch.setattr(TR, "occupied_pin_sites", real)
    good, path, rep = _derived(tmp_path)
    assert _dups(good, path) == [] and rep["mid"]["status"] == "derive"
    assert _measure(good, path)["over"] == 0 and list(site) not in rep["mid"]["added"]
    # only the colliding tap moved
    assert len(rep["mid"]["added"]) == len(rep0["mid"]["added"])
    assert sum(a != b for a, b in zip(rep["mid"]["added"], rep0["mid"]["added"])) == 1


def test_a_pin_that_is_not_hit_moves_nothing(tmp_path, monkeypatch):
    _raw, _path, rep0 = _derived(tmp_path)
    x, y = rep0["mid"]["added"][-1]
    _arst_on(monkeypatch, (x + 0.432, y))                         # near, not the same site
    _raw, _path, rep = _derived(tmp_path)
    assert rep["mid"]["added"] == rep0["mid"]["added"]


def test_span_generator_keeps_off_occupied_pin_sites(tmp_path, monkeypatch):
    import schema as S
    seen = []

    def fake_clear(t, x, y, taken=(), **kw):
        seen.append(list(taken))
        return (200.0, 200.0) if (200.0, 200.0) not in taken else (208.64, 200.0)

    monkeypatch.setattr(S, "tap_clear", fake_clear)
    pins = [(200.0, 200.0)]
    assert TR._clear_of_pins(S, None, 200.0, 200.0, [], pins) == (208.64, 200.0)
    assert TR._clear_of_pins(S, None, 1.0, 1.0, [], []) == (200.0, 200.0)
    import inspect
    for gen in (TR.new_sites, TR.span_sites):
        src = inspect.getsource(gen)
        assert "_clear_of_pins(" in src and "S.tap_clear(" not in src and "occupied_pin_sites(PQ, tn)" in src


def test_failed_export_is_listed_and_counted(tmp_path, monkeypatch, capsys):
    import row_gate as G
    raw = copy.deepcopy(EX)
    raw[TR.FLAG] = {"enable": 1}
    path = _plan(tmp_path, raw)
    monkeypatch.setattr(TR, "_drop_illegal", lambda *a, **k: None)
    real = TR._append_taps

    def append_bad(ck, mode, new, PQ, tn, name_base=None):        # a tap the export validator refuses (outside the outline)
        real(ck, mode, new, PQ, tn, name_base)
        if tn == "mid":
            ck["added_taps"][-1]["xy"] = [-500.0, -500.0]

    monkeypatch.setattr(TR, "_append_taps", append_bad)
    _sel, rep = TR.derive(raw, path, tmp_path)
    rv = TR.reverted(rep)
    assert list(rv) == ["mid"] and rv["mid"].startswith("reverted: ") and "violates outline/halo/tap spacing" in rv["mid"], rep
    for k in ("OT_STAGE", "OT_STAGE1_STRICT"):
        monkeypatch.delenv(k, raising=False)
    R = {"tap_reach": {"types": []}}
    assert G.tapreach_reverts(R, rv) is None                      # stage 1: advisory, named, not silent
    assert R["tap_reach"]["reverted"] == rv and R["stage1_advisories"]["TAPREACH_REVERT"] == rv
    assert G.tapreach_tail(R) == " TAPREACH_REVERT 1 type(s): mid"
    out = capsys.readouterr()
    assert "STAGE1-ADVISORY TAPREACH_REVERT" in out.err and rv["mid"][:40] in out.out
    monkeypatch.setenv("OT_STAGE1_STRICT", "TAPREACH_REVERT")
    assert G.tapreach_reverts({}, rv) == "TAPREACH_REVERT 1 type(s): mid"
    assert G.tapreach_reverts({}, {}) is None and G.tapreach_tail({}) == ""


def _stale_density(monkeypatch):
    """a density type whose two stored added taps are numbered from an older density count (kv3_hgi_v5 on the grown die)"""
    import taps
    from test_density_added_taps import _base
    P, base = _base(monkeypatch)
    n = len(base)
    P.types["hd"]["clock"]["added_taps"] = [dict(name="clk_t%d" % (n - 3), xy=[352.0, 420.16]),
                                            dict(name="clk_t%d" % (n - 2), xy=[352.0, 460.16])]
    taps.density_taps(P, "hd")                                   # the export itself renumbers a contiguous stale run
    return taps, P, n, P.types["hd"]["clock"]


def test_stale_names_default_is_todays_refusal(monkeypatch):
    import pytest
    taps, P, n, ck = _stale_density(monkeypatch)
    nb = TR.append_base(ck, n, False)
    assert nb == n
    TR._append_taps(ck, "density", [(352.0, 500.16)], P, "hd", nb)
    with pytest.raises(ValueError, match="names/order"):
        taps.density_taps(P, "hd")


def test_stale_names_restamp_continues_the_stored_run(monkeypatch):
    taps, P, n, ck = _stale_density(monkeypatch)
    nb = TR.append_base(ck, n, True)
    assert nb == n - 3
    TR._append_taps(ck, "density", [(352.0, 500.16)], P, "hd", nb)
    assert [r["name"] for r in ck["added_taps"]] == ["clk_t%d" % (n - 3 + i) for i in range(3)]
    got = taps.density_taps(P, "hd")
    assert [r[0] for r in got[n:]] == ["clk_t%d" % (n + i) for i in range(3)]


def test_stale_names_restamp_drops_an_illegal_new_tap_by_its_exported_name(monkeypatch):
    import schema as S
    taps, P, n, ck = _stale_density(monkeypatch)
    nb = TR.append_base(ck, n, True)
    TR._append_taps(ck, "density", [(100.0, 100.0), (352.0, 500.16)], P, "hd", nb)       # first one sits on a hard core
    monkeypatch.setattr(S, "tap_grid", lambda PQ, tn: taps.density_taps(PQ, tn))

    class R:
        plan_obj = staticmethod(lambda raw, path: P)
        _reset_caches = staticmethod(lambda PQ: None)

    rec = {}
    assert TR._drop_illegal(None, None, "hd", ck, "density", 2, R, rec, nb, n) is None
    assert [r["xy"] for r in ck["added_taps"]][2] == [352.0, 500.16] and len(ck["added_taps"]) == 3 and rec["dropped_illegal"]


def test_restamp_types_reaches_only_the_named_types(tmp_path, monkeypatch):
    seen = {}
    monkeypatch.setattr(TR, "_solve_type", lambda raw, p, tn, radius, rounds, RF, span, restamp=False, append=False: seen.__setitem__(tn, restamp) or dict(status="unchanged"))
    for cfg, want in (({}, []), ({"restamp_types": "^mid$"}, ["mid"])):
        seen.clear()
        raw = copy.deepcopy(EX)
        raw[TR.FLAG] = dict({"enable": 1}, **cfg)
        TR.derive(raw, _plan(tmp_path, raw), tmp_path)
        assert seen and sorted(t for t, v in seen.items() if v) == want
    import schema as S
    raw = copy.deepcopy(EX)
    out, rep = tmp_path / "o.json", tmp_path / "r.json"
    assert TR.main(["--row", str(_plan(tmp_path, raw, "i.json")), str(out), str(rep), "--restamp-types", "^mid$"]) == 0
    got = json.loads(out.read_text())
    assert got[TR.FLAG] == {"enable": 1, "restamp_types": "^mid$"} and S.validate(got) == []


def _inventory_density(monkeypatch, append):
    """a density type with NO stored added taps and seats beyond the radius, through the real _solve_type on stub geometry"""
    import schema as S
    ck = dict(tap_mode="density")
    raw = {"partition_types": {"hd": dict(outline_um=[1000, 1000], clock=ck)}}
    before = json.dumps(raw, sort_keys=True)
    far = dict(sinks=[(900.0, 900.0, 4.0)], dist=[300.0], kinds=["relay:r"], grid=[("clk", 10.0, 10.0)], own=[0])
    calls = {"froze": 0, "sinks": 0}

    class Fake:
        plan_obj = staticmethod(lambda r, p: r)
        _reset_caches = staticmethod(lambda P: None)
        _freeze_reset_consumers = staticmethod(lambda P, tn, t, rec: calls.__setitem__("froze", calls["froze"] + 1))
        _add_reach_sinks = staticmethod(lambda ck, add: calls.__setitem__("sinks", calls["sinks"] + 1) or add)

    def metrics(P, tn, radius=None, RF=None, span=None):
        n = len(P["partition_types"][tn]["clock"].get("added_taps") or [])
        done = n > 0 or calls["sinks"] > 0
        m = dict(over=0 if done else 1, over220=0 if done else 1, over300=0, c1_max_um=100.0 if done else 300.0,
                 kinds={} if done else {"relay": 1}, span_taps_over_300=0, span_taps=1)
        return m, far

    monkeypatch.setattr(TR, "measure", metrics)
    monkeypatch.setattr(TR, "new_sites", lambda PQ, tn, A, radius, RF: [(900.0, 880.0)])
    TR.new_sites.blocked = []
    monkeypatch.setattr(TR, "_drop_illegal", lambda *a, **k: None)
    monkeypatch.setattr(TR, "_reset_sig", lambda P, tn: ("moved",) if calls["sinks"] else ("base",))
    monkeypatch.setattr(S, "tap_grid", lambda P, tn: [("clk", 10.0, 10.0)] + [(r["name"], *r["xy"]) for r in P["partition_types"][tn]["clock"].get("added_taps") or []])
    rec = TR.solve_type(raw, None, "hd", 200.0, 4, Fake, None, False, append)
    return raw, before, rec, calls


def test_append_off_reverts_and_leaves_the_plan_byte_identical(monkeypatch):
    raw, before, rec, calls = _inventory_density(monkeypatch, False)
    assert rec["status"].startswith("reverted: the new taps move") and json.dumps(raw, sort_keys=True) == before
    assert calls == {"froze": 0, "sinks": 1}
    u = TR.unmet_record(rec)
    assert u["over"] == 1 and "append_types" in u["close"]


def test_append_on_adds_a_tap_behind_the_density_taps_and_freezes_the_reset(monkeypatch):
    raw, _before, rec, calls = _inventory_density(monkeypatch, True)
    ck = raw["partition_types"]["hd"]["clock"]
    assert rec["status"] == "derive" and rec["append"] and calls == {"froze": 1, "sinks": 0}
    assert ck["tap_mode"] == "density" and ck["added_taps"] == [dict(name="clk_t1", xy=[900.0, 880.0])]
    assert TR.unmet_record(rec) is None


def test_append_types_default_off_and_in_row_and_schema(tmp_path, monkeypatch):
    seen = {}
    monkeypatch.setattr(TR, "_solve_type", lambda raw, p, tn, radius, rounds, RF, span, restamp=False, append=False: seen.__setitem__(tn, append) or dict(status="unchanged"))
    for cfg, want in (({}, []), ({"append_types": "^mid$"}, ["mid"])):
        seen.clear()
        raw = copy.deepcopy(EX)
        raw[TR.FLAG] = dict({"enable": 1}, **cfg)
        TR.derive(raw, _plan(tmp_path, raw), tmp_path)
        assert seen and sorted(t for t, v in seen.items() if v) == want
    import schema as S
    out, rep = tmp_path / "o.json", tmp_path / "r.json"
    assert TR.main(["--row", str(_plan(tmp_path, EX, "i.json")), str(out), str(rep), "--append-types", "^mid$"]) == 0
    got = json.loads(out.read_text())
    assert got[TR.FLAG] == {"enable": 1, "append_types": "^mid$"} and S.validate(got) == []


def test_unmet_is_printed_with_reason_and_remedy(capsys):
    rep = {"a": dict(status="derive", before={"over": 18, "c1_max_um": 305.6},
                     after={"over": 17, "c1_max_um": 292.9, "kinds": {"plan": 17}}, blocked_seats=[[1.0, 2.0]]),
           "b": dict(status="derive", before={"over": 2, "c1_max_um": 250.0}, after={"over": 0, "c1_max_um": 150.0}),
           "c": dict(status="within reach", before={"over": 0, "c1_max_um": 90.0})}
    got = TR.mark_unmet(rep)
    out = capsys.readouterr().out
    assert list(got) == ["a"] and rep["a"]["unmet"]["over"] == 17 and "unmet" not in rep["b"]
    assert "TAPREACH_UNMET a: 17 seat(s)" in out and "to close:" in out and "TAPREACH_UNMET total: 1 type(s): a" in out
