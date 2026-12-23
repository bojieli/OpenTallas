"""REAL-VIEWS-1119 (COORD 11-19): the die chain passes every signed, pin-matched core view (--core-view) and type view
(--kit) to die_sta_related; unsigned or pin-mismatched blocks stay on the contract with a reason."""
import json
import pytest
import os
import re
import shutil
import subprocess
from pathlib import Path

import die_sta_related as R
import gen_phys as G
import real_views as V
from test_die_sta_core_insertion import REG, _plan

HERE = Path(__file__).resolve().parent


def test_kit_model_measured_insertion_falls_back_to_pin_register():
    kit = {"corners": {"FF": dict(lat_min_ps=40.0, lat_max_ps=210.0)}}
    m = R.kit_model(kit, "FF", "fa", REG)
    assert (m["lat_early"], m["lat_late"]) == (40.0, 210.0) and m["real"]
    assert (m["clkq_max"], m["clkq_min"], m["setup"], m["hold"]) == (68.0, 60.0, 5.6, 22.2)
    full = {"corners": {"FF": dict(lat_min_ps=1, lat_max_ps=2, clkq_max_ps=3, clkq_min_ps=4, setup_ps=5, hold_ps=6)}}
    assert R.kit_model(full, "FF", "fa", REG)["hold"] == 6.0 and R.kit_model(full, "FF", "fa")["clkq_max"] == 3.0


DEF = """VERSION 5.8 ;
UNITS DISTANCE MICRONS 1000 ;
DIEAREA ( 0 0 ) ( 100000 50000 ) ;
COMPONENTS 1 ;
    - u1 DFF + PLACED ( 0 0 ) N ;
END COMPONENTS
PINS 3 ;
    - VDD + NET VDD + SPECIAL + DIRECTION INOUT + USE POWER
      + PORT
        + LAYER M7 ( -144 -100 ) ( 144 100 )
        + FIXED ( 5000 5000 ) N ;
    - d[0] + NET d[0] + DIRECTION INPUT + USE SIGNAL
      + PORT
        + LAYER M5 ( -16 -384 ) ( 16 384 )
        + FIXED ( 10000 300 ) N ;
    - q + NET q + DIRECTION OUTPUT + USE SIGNAL
      + PORT
        + LAYER M4 ( -10 0 ) ( 10 400 )
        + FIXED ( 99700 20000 ) E ;
END PINS
NETS 0 ;
END NETS
"""


def test_def_pins_after_components_and_orientation(tmp_path):
    f = tmp_path / "6_final.def"
    f.write_text(DEF)
    p = V.def_pins(f)
    assert set(p) == {"d[0]", "q"}                                   # power pins skipped
    assert p["d[0]"] == ("M5", 10.0, 0.3)
    assert p["q"][0] == "M4" and abs(p["q"][1] - 99.9) < 1e-9 and abs(p["q"][2] - 20.0) < 1e-9   # E: (x,y)->(y,-x)


def test_digest_reads_compressed_def_strips_export_suffix_and_reuses_pins(tmp_path):
    el = tmp_path / "exp" / "dz" / "fa__ax_0123456789"
    el.mkdir(parents=True)
    corner = {"insertion_pinflops": {"min": 50.0, "max": 260.0, "n": 3}}
    (el / "signoff.json").write_text(json.dumps({"verdict": "SIGNED", "corners": {"tt": corner, "ff": corner}}))
    (el / "6_final.def").write_text(DEF)
    subprocess.run(["zstd", "-q", "--rm", str(el / "6_final.def")], check=True)
    out = tmp_path / "digest.json"
    V.digest(tmp_path / "exp", "dz", out, {"fa"})
    first = json.loads(out.read_text())
    (key, v), = first["elements"].items()
    assert v["pins"]["d[0]"] == ["M5", 10.0, 0.3]
    assert re.sub(r"__(a\d+_\d{4}|legalrows_\d+)$", "", key) == "fa"     # also stripped by older pinned copies
    assert V.VARIANT.sub("", "fa__a1_1108__ax_0123456789") == "fa"
    (el / "6_final.def.zst").unlink()                                # unchanged record: pins come from prev
    V.digest(tmp_path / "exp", "dz", out, {"fa"}, prev=first)
    assert json.loads(out.read_text())["elements"] == first["elements"]


def test_digest_carries_related_pairs_to_the_type(tmp_path, monkeypatch):
    el = tmp_path / "exp" / "dz" / "fa"
    el.mkdir(parents=True)
    corner = {"insertion_pinflops": {"min": 50.0, "max": 260.0, "n": 3}}
    (el / "signoff.json").write_text(json.dumps({"verdict": "SIGNED", "corners": {"tt": corner, "ff": corner}}))
    (el / "6_final.def").write_text(DEF)
    (el / "related_pairs.json").write_text(json.dumps({"related_pairs": {"fa_block": [["clk_a", "clk_b"]]}}))
    out = tmp_path / "digest.json"
    V.digest(tmp_path / "exp", "dz", out)
    monkeypatch.setattr(G, "type_pins", lambda P, t: [("d", 0, "M5", 10.0, 0.0, "S")])
    args, st = V.resolve_types(_plan(early=False), None, tmp_path / "rv", False, [json.loads(out.read_text())])
    assert st["fa"]["related_pairs"] == 1
    assert json.loads((tmp_path / "rv" / "related_pairs" / "fa.json").read_text()) == {"related_pairs": {"fa": [["clk_a", "clk_b"]]}}


def _plan_tree(tmp_path, view_pins, plan_pins, signed=True):
    raw = _plan(early=False)
    raw["partition_types"]["fa"]["hard_cores"][0]["pins_file"] = "pins/cmod.json"
    pd = tmp_path / "physical" / "die_plan" / "dz"
    (pd / "pins").mkdir(parents=True)
    (pd / "pins" / "cmod.json").write_text(json.dumps(plan_pins))
    (pd / "plan.json").write_text(json.dumps(raw))
    vd = tmp_path / "views" / "cmod"
    vd.mkdir(parents=True)
    for c in ("tt", "ff"):
        (vd / f"cmod_{c}.lib").write_text("library(x) {}\n")
    (vd / "pins.json").write_text(json.dumps(view_pins))
    if signed:
        (vd / "signoff.json").write_text(json.dumps({"verdict": "SIGNED"}))
    return pd / "plan.json", tmp_path / "views"


PINS = {"pins": [{"name": "clk", "layer": "M5", "x": 1.0, "y": 0.0}, {"name": "d", "layer": "M5", "x": 2.0, "y": 0.0}]}


def test_signed_core_with_matching_pins_is_real(tmp_path, monkeypatch):
    monkeypatch.setattr(R, "parse_etm", lambda path, load: {})       # dummy libs
    plan, root = _plan_tree(tmp_path, PINS, PINS)
    args, st = V.resolve_cores(json.loads(plan.read_text()), plan, [root], tmp_path / "rv")
    assert st["cmod"]["status"] == "REAL" and st["cmod"]["verdict"] == "SIGNED"
    assert len(args) == 1 and args[0].startswith("--core-view=cmod=")
    vdir = Path(args[0].split("=", 2)[2])
    assert (vdir / "cmod_tt.lib").exists() and json.loads((vdir / "provenance.json").read_text())["kit"]["pins_sha256"]


def test_signed_core_pins_from_byte_equal_export_record(tmp_path, monkeypatch):
    monkeypatch.setattr(R, "parse_etm", lambda path, load: {})       # dummy libs
    plan, root = _plan_tree(tmp_path, PINS, PINS)
    (root / "cmod" / "pins.json").unlink()
    sha = V._sha(root / "cmod" / "signoff.json")
    dg = lambda x: [{"elements": {"cmod": {"signoff_sha256": sha, "pins": {"clk": ["M5", 1.0, 0.2], "d": ["M5", x, 0.2]}}}}]
    run = lambda x, o: V.resolve_cores(json.loads(plan.read_text()), plan, [root], tmp_path / o, digests=dg(x))
    assert run(2.0, "rv1")[1]["cmod"]["status"] == "REAL"
    assert run(2.5, "rv2")[1]["cmod"]["status"] == "CONTRACT"        # routed pin moved along the face


def test_unsigned_or_moved_core_stays_contract(tmp_path, monkeypatch):
    monkeypatch.setattr(R, "parse_etm", lambda path, load: {})       # dummy libs
    plan, root = _plan_tree(tmp_path / "a", PINS, PINS, signed=False)
    args, st = V.resolve_cores(json.loads(plan.read_text()), plan, [root], tmp_path / "a" / "rv")
    assert args == [] and st["cmod"]["status"] == "CONTRACT" and "verdict None" in st["cmod"]["reasons"][-1]
    moved = {"pins": [dict(PINS["pins"][0]), dict(PINS["pins"][1], x=2.5)]}
    plan, root = _plan_tree(tmp_path / "b", PINS, moved)
    args, st = V.resolve_cores(json.loads(plan.read_text()), plan, [root], tmp_path / "b" / "rv")
    assert args == [] and st["cmod"]["status"] == "CONTRACT" and "pins mismatch" in st["cmod"]["reasons"][-1]


def test_type_kit_from_export_digest_needs_pin_match(tmp_path, monkeypatch):
    monkeypatch.setattr(G, "type_pins", lambda P, t: [("d", 0, "M5", 10.0, 0.0, "S")])
    kit = {"corners": {"TT": dict(lat_min_ps=50.0, lat_max_ps=260.0), "FF": dict(lat_min_ps=40.0, lat_max_ps=200.0)}}
    el = lambda pins, verdict="LOCAL_PASS_NEEDS_PARENT": dict(verdict=verdict, kit=kit, pins=pins, record="h:/x/signoff.json")
    plan = _plan(early=False)
    good = {"elements": {"fa__a1_1108": el({"d[0]": ["M5", 10.0, 0.3]}), "fb": el({"d[0]": ["M5", 10.05, 0.3]}),
                         "fx": el({"d[0]": ["M5", 10.0, 0.3]})}}
    args, st = V.resolve_types(plan, None, tmp_path, False, [good])
    assert st["fa"]["status"] == "REAL" and st["fa"]["verdict"] == "LOCAL_PASS_NEEDS_PARENT"   # re-sign suffix stripped
    assert st["fb"]["status"] == "CONTRACT" and "moved 1" in st["fb"]["reasons"][-1]          # 50 nm along the face
    assert args == [f"--kit=fa={tmp_path / 'kits' / 'fa.json'}"]
    assert json.loads((tmp_path / "kits" / "fa.json").read_text())["corners"]["FF"]["lat_max_ps"] == 200.0
    bad = {"elements": {"fa": el({"d[0]": ["M5", 10.0, 0.3]}, verdict="NOT SIGNED")}}
    _, st = V.resolve_types(plan, None, tmp_path, False, [bad])
    assert st["fa"]["status"] == "CONTRACT" and "NOT SIGNED" in st["fa"]["reasons"][-1]


def test_report_prints_measured_next_to_contract(tmp_path, capsys):
    cls = dict(pairs=12, worst_hold_slack_ps=-120.0, kit_contract_hold=dict(worst_hold_bound_ps=-80.0),
               hold_measured=dict(hold_margin_ps=14.5, pairs_measured=10, pairs_unmeasured=2, neg_pairs=0,
                                  status="BLOCKED(kits)"))
    (tmp_path / "die_sta_related.json").write_text(json.dumps({"corners": {"FF": {"classes": {"intra": cls}}}}))
    assert V.report(tmp_path) == 0
    out = capsys.readouterr().out
    assert "CONTRACT all-pair -120.0 kit-contract -80.0 | MEASURED 14.5 (10 measured, 2 unmeasured" in out
    assert json.loads((tmp_path / "hold_report.json").read_text())[0]["measured_hold_ps"] == 14.5


STUB_RV = r'''import sys, pathlib
a = sys.argv[1:]
if a[0] == "report":
    print("HOLD-REPORT stub", " ".join(a)); sys.exit(0)
o = pathlib.Path(a[a.index("--out") + 1]); o.mkdir(parents=True, exist_ok=True)
(o / "args.txt").write_text("--core-view=cmod=/v/cmod\n--kit=fa=/k/fa.json\n"); (o / "real_views.json").write_text('{"cores": {}, "types": {}}'); print("REAL_VIEWS cores 1/1 types 1/2")
'''
STUB_STA = r'''import sys, pathlib
a = sys.argv[1:]
o = pathlib.Path(a[a.index("--out") + 1]); o.mkdir(parents=True, exist_ok=True)
(o / "argv.txt").write_text("\n".join(a))
'''
OK = "import sys; open(sys.argv[sys.argv.index('--out') + 1], 'w').write('{}')\n"


def _chain(tmp_path, kit_fallback):
    t = tmp_path / "tools" / "die_plan"
    (tmp_path / "tools" / "s81_head").mkdir(parents=True)
    t.mkdir(parents=True)
    shutil.copy(HERE / "die_chain_ca.sh", t)
    (t / "real_views.py").write_text(STUB_RV)
    (t / "die_sta_related.py").write_text(STUB_STA + ("# def kit_model(spec, corner, name, reg=None)\n" if kit_fallback else ""))
    (t / "count_align_bind.py").write_text(OK)
    (t / "count_align_plan.py").write_text(OK.replace("'{}'", "'{\"summary\": {}}'"))     # the document the verdict reads (#791): an object with a summary
    (tmp_path / "tools" / "s81_head" / "landed_phase_ocv.py").write_text(OK)
    (tmp_path / "plan.json").write_text("{}")
    env = dict(os.environ)
    env.pop("CA_TOOLS", None)
    r = subprocess.run(["bash", str(t / "die_chain_ca.sh"), str(tmp_path / "proof"), str(tmp_path / "plan.json"),
                        str(tmp_path / "out"), "inv2", "--extra"], env=env, capture_output=True, text=True)
    chain = (tmp_path / "out" / "CHAIN.log").read_text()
    argv = lambda d: (tmp_path / "out" / d / "argv.txt").read_text().split("\n")
    return r, chain, argv


def test_chain_passes_views_to_both_sta_runs(tmp_path):
    r, chain, argv = _chain(tmp_path, kit_fallback=True)
    assert r.returncode == 0, r.stderr
    assert "REAL_VIEWS cores 1/1 types 1/2" in chain and "HOLD-REPORT stub" in chain
    for d in ("sta_ca", "sta_legacy"):
        a = argv(d)
        assert "--core-view=cmod=/v/cmod" in a and "--kit=fa=/k/fa.json" in a and a[-1] == "--extra"


def test_chain_hands_the_real_views_document_to_the_hold_report(tmp_path):
    r, chain, argv = _chain(tmp_path, kit_fallback=True)
    assert f"--views {tmp_path / 'out' / 'real_views' / 'real_views.json'}" in chain


def test_chain_drops_kits_for_tools_without_register_fallback(tmp_path):
    r, chain, argv = _chain(tmp_path, kit_fallback=False)
    assert r.returncode == 0, r.stderr
    assert "kits SKIPPED" in chain
    a = argv("sta_ca")
    assert "--core-view=cmod=/v/cmod" in a and not any(x.startswith("--kit=") for x in a)


def test_core_view_without_boundary_arcs_stays_contract(tmp_path, monkeypatch):
    plan, root = _plan_tree(tmp_path, PINS, PINS)

    def etm(path, load):
        raise SystemExit(f"{path}: missing boundary arcs (out 0 setup 9 hold 9)")
    monkeypatch.setattr(R, "parse_etm", etm)
    args, st = V.resolve_cores(json.loads(plan.read_text()), plan, [root], tmp_path / "rv")
    assert args == [] and st["cmod"]["status"] == "CONTRACT"
    assert "ETM unusable (tt: missing boundary arcs" in st["cmod"]["reasons"][-1]


def test_report_count_aligned_landed_is_info(tmp_path, capsys):
    """KV-DIE 12-01: landed single-cycle hold of a count-aligned die is INFO; the other classes keep their status."""
    hm = dict(hold_margin_ps=-1005.2, pairs_measured=2, pairs_unmeasured=0, neg_pairs=1, status="FAIL")
    cls = dict(pairs=2, worst_hold_slack_ps=-1011.0, hold_measured=hm)
    rec = dict(physical_landings=True, corners=dict(FF=dict(classes=dict(intra=cls, landed=cls))),
               count_aligned=dict(FF=dict(crossings=1, need_ps=100.0, below_need=0, rows=[dict(margin_lo_ps=120.0)],
                                          start_skew=dict(fail=0))))
    (tmp_path / "die_sta_related.json").write_text(json.dumps(rec))
    assert V.report(tmp_path) == 0
    rows = {x["cls"]: x["status"] for x in json.loads((tmp_path / "hold_report.json").read_text())}
    assert rows["intra"] == "FAIL" and rows["landed"].startswith("INFO")
    assert "worst lag margin 120.0" in capsys.readouterr().out
    rec["physical_landings"] = False
    (tmp_path / "die_sta_related.json").write_text(json.dumps(rec))
    V.report(tmp_path)
    rows = {x["cls"]: x["status"] for x in json.loads((tmp_path / "hold_report.json").read_text())}
    assert rows["landed"].startswith("FAIL") and "physical-landings" in rows["landed"]
    del rec["count_aligned"]
    (tmp_path / "die_sta_related.json").write_text(json.dumps(rec))
    V.report(tmp_path)
    assert {x["status"] for x in json.loads((tmp_path / "hold_report.json").read_text())} == {"FAIL"}


def test_plan_die_reads_the_dict_form_of_the_die_field_without_a_die_plan_path():
    """plan_vt2_d.json: plan['die'] = {'name', 'label'} and the file sits in real4/ (no die_plan path component): the die was None and the store was never read"""
    assert V.plan_die("/x/real4/plan_vt2_d.json", {"die": {"name": "s81_head", "label": "x"}}) == "s81_head"
    assert V.plan_die("/x/real4/p.json", {"die": "s81_head"}) == "s81_head"
    assert V.plan_die("/x/physical/die_plan/dz/p.json", {}) == "dz" and V.plan_die("/x/real4/p.json", {}) is None
    for bad in ({"label": "x"}, {"name": ""}, ""):          # a die that is present but has no name is an error, not 'no die'
        with pytest.raises(ValueError):
            V.plan_die("/x/physical/die_plan/dz/p.json", {"die": bad})


def test_main_reads_the_store_for_a_plan_whose_die_field_is_a_dict(tmp_path, monkeypatch):
    """real plan form (die dict, plan outside physical/die_plan): the signed type is REAL, the unsigned one stays CONTRACT with its reason"""
    monkeypatch.setattr(G, "type_pins", lambda P, t: [("d", 0, "M5", 10.0, 0.0, "S")])
    kit = {"corners": {"TT": dict(lat_min_ps=50.0, lat_max_ps=260.0), "FF": dict(lat_min_ps=40.0, lat_max_ps=200.0)}}
    el = lambda verdict: dict(verdict=verdict, kit=kit, pins={"d[0]": ["M5", 10.0, 0.3]}, record="h:/x/signoff.json")
    raw = _plan(early=False)
    raw["die"] = dict(raw.get("die") or {}, name="dz", label="test die")      # the die dict also carries outline_um
    (tmp_path / "real4").mkdir()
    (tmp_path / "real4" / "plan_vt2_d.json").write_text(json.dumps(raw))
    store = tmp_path / "store"; store.mkdir()
    (store / "digest_dz.json").write_text(json.dumps({"elements": {"fa": el("LOCAL_PASS_NEEDS_PARENT"), "fb": el("NOT SIGNED")}}))
    assert V.main([str(tmp_path / "real4" / "plan_vt2_d.json"), "--out", str(tmp_path / "rv"), "--store", str(store)]) == 0
    rep = json.loads((tmp_path / "rv" / "real_views.json").read_text())
    assert rep["die"] == "dz" and rep["types"]["fa"]["status"] == "REAL"
    assert rep["types"]["fb"]["status"] == "CONTRACT" and "NOT SIGNED" in rep["types"]["fb"]["reasons"][-1]


def _hm(tmp_path, **over):
    """-> (plan dict, plan path, root, record) of an unsigned vendor view dir cmod (libs + LEF) and its macro record"""
    plan, root = _plan_tree(tmp_path, PINS, PINS, signed=False)
    vd = root / "cmod"; (vd / "cmod.lef").write_text("MACRO cmod\nEND cmod\n")
    sh = V._sha
    rec = dict(source="vendor memory compiler 1114", lib_tt_sha256=sh(vd / "cmod_tt.lib"), lib_ff_sha256=sh(vd / "cmod_ff.lib"),
               lef_sha256=sh(vd / "cmod.lef"), pins_sha256=sh(plan.parent / "pins" / "cmod.json"))
    rec.update(over)
    return json.loads(plan.read_text()), plan, root, rec


def test_hard_macro_with_matching_shas_is_hard_macro_never_real(tmp_path, monkeypatch):
    monkeypatch.setattr(R, "parse_etm", lambda path, load: {})
    raw, plan, root, rec = _hm(tmp_path)
    args, st = V.resolve_cores(raw, plan, [root], tmp_path / "rv", hard_macros={"cmod": rec})
    assert st["cmod"]["status"] == "HARD_MACRO" and st["cmod"]["source"] == rec["source"] and "verdict" not in st["cmod"]
    assert len(args) == 1 and args[0].startswith("--core-view=cmod=")
    prov = json.loads((Path(args[0].split("=", 2)[2]) / "provenance.json").read_text())
    assert prov["hard_macro"]["lef_sha256"] == rec["lef_sha256"] and "HARD_MACRO" in prov["note"]


def test_hard_macro_stays_contract_on_any_sha_or_source_mismatch(tmp_path, monkeypatch):
    monkeypatch.setattr(R, "parse_etm", lambda path, load: {})
    for k, bad in (("lib_tt_sha256", "0" * 64), ("lib_ff_sha256", "0" * 64), ("lef_sha256", "0" * 64), ("pins_sha256", "0" * 64), ("source", "")):
        sub = tmp_path / k; sub.mkdir()
        raw, plan, root, rec = _hm(sub, **{k: bad})
        args, st = V.resolve_cores(raw, plan, [root], sub / "rv", hard_macros={"cmod": rec})
        assert args == [] and st["cmod"]["status"] == "CONTRACT", k
    sub = tmp_path / "nolef"; sub.mkdir()
    raw, plan, root, rec = _hm(sub); (root / "cmod" / "cmod.lef").unlink()
    assert V.resolve_cores(raw, plan, [root], sub / "rv", hard_macros={"cmod": rec})[1]["cmod"]["status"] == "CONTRACT"


def test_a_signed_core_is_not_taken_as_hard_macro_and_the_class_is_opt_in(tmp_path, monkeypatch):
    monkeypatch.setattr(R, "parse_etm", lambda path, load: {})
    plan, root = _plan_tree(tmp_path, PINS, PINS)
    _, st = V.resolve_cores(json.loads(plan.read_text()), plan, [root], tmp_path / "rv", hard_macros={})
    assert st["cmod"]["status"] == "REAL"
    raw, plan2, root2, rec = _hm(tmp_path / "u" if (tmp_path / "u").mkdir() is None else tmp_path)
    assert V.resolve_cores(raw, plan2, [root2], tmp_path / "rv2")[1]["cmod"]["status"] == "CONTRACT"      # no record given: unsigned stays contract


def test_coverage_names_hard_macros_apart_and_counts_them_complete_only_with_everything_else_real():
    rv = dict(cores={"sram": {"status": "HARD_MACRO"}, "k": {"status": "REAL"}}, types={"t": {"status": "REAL"}})
    c = V.coverage(rv)
    assert c["hard_macro_cores"] == ["sram"] and c["cores_real"] == 1 and c["cores"] == 2 and c["complete"] is True and c["contract_cores"] == []
    rv["cores"]["x"] = {"status": "CONTRACT"}
    assert V.coverage(rv)["complete"] is False and V.coverage(rv)["contract_cores"] == ["x"]


def test_main_rejects_a_hard_macro_document_of_the_wrong_schema(tmp_path, capsys):
    raw = _plan(early=False); raw["die"] = dict(raw.get("die") or {}, name="dz")
    p = tmp_path / "p.json"; p.write_text(json.dumps(raw))
    hm = tmp_path / "hm.json"; hm.write_text(json.dumps({"macros": {}}))
    assert V.main([str(p), "--out", str(tmp_path / "o"), "--hard-macros", str(hm)]) == 2 and "ot_hard_macro_record/1" in capsys.readouterr().err
