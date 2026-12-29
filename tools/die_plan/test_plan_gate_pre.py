"""tests for plan_gate_pre.py (PLAN-GATE-PRE-1115): synthetic bind trees, one per failure class seen on 11-15."""
import json
import os
import subprocess
import sys
import textwrap
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import plan_gate_pre as G  # noqa: E402

SCHEMA_PY = '''
SCHEMA = {"type": "object", "additionalProperties": False, "properties": {
    "die": {"type": "string"},
    "partition_types": {"type": "object", "additionalProperties": {"type": "object", "additionalProperties": False,
        "properties": {"reset": {"type": "object"}, "hard": {"type": "boolean"}, "hard_cores": {"type": "array"}, "ft_slots": {"type": "array"}, "internal_stations": {"type": "array"}, "clock": {"type": "object", "additionalProperties": False, "properties": {"tap": {"type": "number"}%s}}}}},
    "asbuilt": {"type": "object"}}}
%s
def validate_structure(obj):
    errs = []
    def chk(v, s, path):
        if s.get("type") == "object":
            if not isinstance(v, dict):
                errs.append(path + ": expected object"); return
            props = s.get("properties", {}); addl = s.get("additionalProperties", True)
            for k, x in v.items():
                if k in props: chk(x, props[k], path + "." + k)
                elif addl is False: errs.append(path + ": unknown key '" + k + "'")
                elif isinstance(addl, dict): chk(x, addl, path + "." + k)
    chk(obj, SCHEMA, "$")
    return errs

def core_tap_early_ps(P, tp, corner="TT"):
    return 0.0
'''
BAND = ', "band_fixed_um": {"type": "number"}'
GEN = '''
import schema
import reset_tree as RT
from reset_tree import pin_root_copies
def f(P, tp):
    return schema.core_tap_early_ps(P, tp, "FF", 1)
def g():
    return RT.pin_root_copies(1)
'''
GEN_OK = '''
import schema
import reset_tree as RT
def f(P, tp):
    return schema.core_tap_early_ps(P, tp, "FF")
def g():
    return RT.pin_root_copies(1, 2)
'''
RT_NEW = "def pin_root_copies(a, b):\n    return a\n"
RT_OLD = "def other():\n    return 1\n"


@pytest.fixture(autouse=True)
def _relaynames_off_by_default(monkeypatch):
    """the fixtures here carry stub reset rows no tree can be built from (RELAYNAMES-UNCHECKED); the RELAYNAMES tests switch it back on"""
    monkeypatch.setenv("OT_PRE_RELAYNAMES", "off")


def mk_tree(root, schema_extra="", gen=GEN_OK, rt=RT_NEW, dump=True):
    d = Path(root) / "tools" / "die_plan"
    d.mkdir(parents=True)
    (d / "schema.py").write_text(SCHEMA_PY % (schema_extra, ""))
    (d / "gen_phys.py").write_text(gen)
    (d / "reset_tree.py").write_text(rt)
    (d / "test_x.py").write_text("import schema\nschema.nothing_here()\n")   # tests are not callers
    if dump:   # in a child process: never import the tree's `schema` into this session (the real one is on sys.path)
        out = subprocess.run([sys.executable, "-I", "-c", "import json, sys; sys.path.insert(0, sys.argv[1]); import schema; "
                              "print(json.dumps(schema.SCHEMA, indent=1))", str(d)],
                             capture_output=True, text=True, check=True).stdout
        (d / "die_plan.schema.json").write_text(out)
    return Path(root)


def plan(tmp, keys=None, rows=None, asbuilt=None, name="plan.json"):
    clock = {"tap": 1.0}
    clock.update(keys or {})
    t = {"clock": clock}
    if rows is not None:
        t["reset"] = {"consumer_localization": rows}
    p = {"die": "x", "partition_types": {"ty1": t}}
    if asbuilt is not None:
        p["asbuilt"] = asbuilt
    f = Path(tmp) / name
    f.write_text(json.dumps(p))
    return f


def chk(*a, **k):
    """what a check found: FAIL lines, and the report-only classes' lines (WARN REPORT-ONLY, GATE-SPEEDUP) read back as FAIL"""
    # the toy plans here ("die": "x") are not loadable by schema.Plan, which TAPREBIND would report as FAIL TAPREBIND-UNCHECKED
    # (test_tap_rebind.py covers that class); the classes these tests judge do not solve taps
    sk = k.get("skip") or ()
    # and they carry no as-built: PRE-UNRESOLVED-FAIL-1216 makes that FAIL INPUT-NO-ASBUILT unless --skip ASBUILT (tested below)
    k["skip"] = ((sk,) if isinstance(sk, str) else tuple(sk)) + ("TAPREBIND", "ASBUILT")
    fs = [x.replace("WARN REPORT-ONLY ", "FAIL ", 1) if x.startswith("WARN REPORT-ONLY ") else x for x in G.check(*a, **k)]
    return [x for x in fs if x.startswith("FAIL")]


def kinds(fs):
    return sorted({x.split()[1] for x in fs if x.startswith("FAIL")})


def test_clean_tree_passes(tmp_path):
    tree = mk_tree(tmp_path / "t")
    assert chk(tree, plan(tmp_path)) == []


def test_schema_unknown_key_is_the_g1d_miss(tmp_path):
    tree = mk_tree(tmp_path / "t")          # bind tree: B6gE schema, no band keys
    fs = chk(tree, plan(tmp_path, {"band_fixed_um": 3}))
    assert kinds(fs) == ["SCHEMA-UNKNOWN-KEY"] and "band_fixed_um" in fs[0] and "overlay" in fs[0]


def test_schema_tree_skew_vs_compose_tree(tmp_path):
    bind = mk_tree(tmp_path / "bind")
    comp = mk_tree(tmp_path / "comp", schema_extra=BAND)
    fs = chk(bind, plan(tmp_path), compose_tree=comp)
    assert kinds(fs) == ["SCHEMA-TREE-SKEW"] and "band_fixed_um" in fs[0]
    assert chk(comp, plan(tmp_path, {"band_fixed_um": 1}), compose_tree=comp) == []


def test_schema_json_stale_is_a_warning_only(tmp_path):
    tree = mk_tree(tmp_path / "t")
    (tree / "tools/die_plan/die_plan.schema.json").write_text("{}\n")
    fs = G.check(tree, plan(tmp_path), skip=("ASBUILT", "TAPREBIND"))
    assert fs and fs[0].startswith("WARN SCHEMA-JSON-STALE") and kinds(fs) == []


def test_schema_does_not_import(tmp_path):
    tree = mk_tree(tmp_path / "t")
    (tree / "tools/die_plan/schema.py").write_text("raise RuntimeError('boom')\n")
    fs = chk(tree, plan(tmp_path), skip=("TOOLS",))
    assert kinds(fs) == ["SCHEMA-LOAD"] and "boom" in fs[0]


def test_tools_skew_is_the_kv_7u_tree(tmp_path):
    tree = mk_tree(tmp_path / "t", gen=GEN, rt=RT_OLD)
    fs = chk(tree, plan(tmp_path))
    txt = "\n".join(fs)
    assert kinds(fs) == ["TOOLS-SKEW"]
    assert "core_tap_early_ps" in txt and "4 positional arguments, def takes 3" in txt   # arity
    assert "reset_tree.pin_root_copies" in txt                                                  # missing attribute
    assert "from reset_tree import pin_root_copies" in txt                                       # missing import


def test_tools_ignores_shadowed_guarded_and_dunder(tmp_path):
    gen = textwrap.dedent('''
        import schema
        import reset_tree as RT
        def a(schema):
            return schema.get("x")                 # parameter shadows the module
        def b():
            return hasattr(RT, "later") and RT.later
        def c():
            return RT.__file__
        def d():
            import reset_tree as LC                # same local name, two modules: ambiguous
            return LC.nothing
        def e():
            import schema as LC
            return LC.nothing
    ''')
    tree = mk_tree(tmp_path / "t", gen=gen)
    assert chk(tree, plan(tmp_path)) == []


def test_tools_keyword_and_star_calls(tmp_path):
    gen = "import schema\ndef a(x):\n    schema.core_tap_early_ps(*x)\n    schema.core_tap_early_ps(1, 2, corner='FF')\n" \
          "    schema.core_tap_early_ps(1, 2, nope=1)\n"
    tree = mk_tree(tmp_path / "t", gen=gen)
    fs = chk(tree, plan(tmp_path))
    assert len(fs) == 1 and "unexpected keyword 'nope'" in fs[0]


def test_tools_syntax_error_named(tmp_path):
    tree = mk_tree(tmp_path / "t")
    (tree / "tools/die_plan/bad.py").write_text("def (:\n")
    fs = chk(tree, plan(tmp_path))
    assert kinds(fs) == ["TOOLS-SYNTAX"] and "bad.py" in fs[0]


def test_input_closure_names_every_missing_path(tmp_path):
    tree = mk_tree(tmp_path / "t")
    base = tmp_path / "src"
    (base / "rtl").mkdir(parents=True)
    (base / "rtl/a.sv").write_text("x")
    (base / "hp").mkdir()
    ab = {"base": str(base), "files": ["rtl/a.sv", "rtl/gone.sv"], "rtl_roots": ["rtl", "nodir"],
          "hard_params": ["hp/col_h9.hard_params.json"], "map_file": str(tmp_path / "map.json"),
          "clock_landing_table": "sc.json"}
    fs = chk(tree, plan(tmp_path, asbuilt=ab))
    txt = "\n".join(fs)
    assert kinds(fs) == ["INPUT-MISSING"]
    for want in ("rtl/gone.sv", "nodir", "col_h9.hard_params.json", "map.json", "sc.json"):
        assert want in txt
    assert "a.sv" not in txt.replace("gone.sv", "")
    (base / "hp/col_h9.hard_params.json").write_text("{}")
    fs2 = chk(tree, plan(tmp_path, asbuilt=ab))
    assert "col_h9" not in "\n".join(fs2)


def test_input_relative_base_and_override_manifest(tmp_path):
    tree = mk_tree(tmp_path / "t")
    (tmp_path / "m/src").mkdir(parents=True)
    (tmp_path / "m/src/f.sv").write_text("x")
    abf = tmp_path / "m/ab.json"
    abf.write_text(json.dumps({"base": "src", "files": ["f.sv", "g.sv"]}))
    fs = chk(tree, plan(tmp_path), asbuilt=abf)
    assert len(fs) == 1 and "g.sv" in fs[0] and "f.sv" not in fs[0].replace("g.sv", "")


def test_input_no_asbuilt_warn_or_fail(tmp_path):
    tree = mk_tree(tmp_path / "t")
    assert kinds(chk(tree, plan(tmp_path))) == []                                  # --skip ASBUILT: run without it (WARN)
    assert kinds(chk(tree, plan(tmp_path), require_asbuilt=True)) == ["INPUT-NO-ASBUILT"]   # --require-asbuilt beats the skip
    # PRE-UNRESOLVED-FAIL-1216: without the explicit skip, an unresolvable as-built is a FAIL, never a silent PASS
    fs = G.check(tree, plan(tmp_path), skip=("TAPREBIND",))
    assert [x.split()[1] for x in fs if x.startswith("FAIL")] == ["INPUT-NO-ASBUILT"]


def test_rows_need_proof_unless_equal_to_baseline(tmp_path):
    tree = mk_tree(tmp_path / "t")
    base = plan(tmp_path, name="base.json")
    p = plan(tmp_path, rows=[{"a": 1}])
    fs = chk(tree, p, baseline=base)
    assert kinds(fs) == ["ROWS-NO-PROOF"] and "ty1" in fs[0]
    assert chk(tree, p, baseline=plan(tmp_path, rows=[{"a": 1}], name="b2.json")) == []   # unchanged rows
    assert kinds(chk(tree, p)) == ["ROWS-NO-PROOF"]                                        # no baseline: all rows


def test_rows_proof_pass_stale_and_withdrawn(tmp_path):
    tree = mk_tree(tmp_path / "t")
    base = plan(tmp_path, name="base.json")
    p = plan(tmp_path, rows=[{"a": 1}])
    pf = tmp_path / "proof.json"
    pr = G.mkproof(p, base, "QC-SC-ROWS-1115", "ev.log")
    pf.write_text(json.dumps(pr))
    assert chk(tree, p, baseline=base, proofs=[pf]) == []
    p2 = plan(tmp_path, rows=[{"a": 2}], name="p2.json")                    # rows changed after the dry-run
    assert kinds(chk(tree, p2, baseline=base, proofs=[pf])) == ["ROWS-PROOF-STALE"]
    pr["result"] = "withdrawn"
    pf.write_text(json.dumps(pr))
    assert kinds(chk(tree, p, baseline=base, proofs=[pf])) == ["ROWS-NO-PROOF", "ROWS-PROOF-NOT-PASS"]
    pf.write_text(json.dumps({"schema": "other"}))
    assert "ROWS-PROOF-SCHEMA" in kinds(chk(tree, p, baseline=base, proofs=[pf]))


def test_rows_file_needs_proof_naming_its_sha(tmp_path):
    tree = mk_tree(tmp_path / "t")
    rf = tmp_path / "rows.json"
    rf.write_text("[1]")
    p = plan(tmp_path)
    assert kinds(chk(tree, p, rows_files=[rf])) == ["ROWS-NO-PROOF"]
    import hashlib
    sha = hashlib.sha256(rf.read_bytes()).hexdigest()[:16]
    (tmp_path / "rows.json.proof.json").write_text(json.dumps(
        {"schema": G.PROOF_SCHEMA, "result": "pass", "files": {"rows.json": sha}}))
    assert chk(tree, p, rows_files=[rf]) == []


def test_cli_exit_codes_and_mkproof(tmp_path):
    tree = mk_tree(tmp_path / "t")
    p = plan(tmp_path, {"band_fixed_um": 3})
    me = Path(G.__file__)
    r = subprocess.run([sys.executable, "-I", str(me), "check", "--tree", str(tree), "--plan", str(p), "--skip", "ASBUILT", "--skip", "TAPREBIND"],
                       capture_output=True, text=True)
    assert r.returncode == 1 and "PLAN-GATE-PRE FAIL" in r.stdout and "SCHEMA-UNKNOWN-KEY" in r.stdout
    ok = plan(tmp_path, name="ok.json")
    r = subprocess.run([sys.executable, "-I", str(me), "check", "--tree", str(tree), "--plan", str(ok), "--skip", "ASBUILT", "--skip", "TAPREBIND"],
                       capture_output=True, text=True)
    assert r.returncode == 0 and "PLAN-GATE-PRE PASS" in r.stdout
    r = subprocess.run([sys.executable, "-I", str(me), "check", "--tree", str(tree), "--plan", str(tmp_path / "none.json")],
                       capture_output=True, text=True)
    assert r.returncode == 2
    rp = plan(tmp_path, rows=[{"a": 1}], name="rp.json")
    out = tmp_path / "pf.json"
    r = subprocess.run([sys.executable, "-I", str(me), "mkproof", "--plan", str(rp), "--lane", "L", "--evidence", "e",
                        "--out", str(out)], capture_output=True, text=True)
    assert r.returncode == 0 and json.loads(out.read_text())["types"].keys() == {"ty1"}


def geom_plan(tmp, cores, ft=None, st=None, rst=None, name="geom.json", hard=False):
    t = {"clock": {"tap": 1.0}, "hard_cores": cores}
    if ft:
        t["ft_slots"] = ft
    if st:
        t["internal_stations"] = st
    if rst:
        t["reset"] = rst
    p = {"die": "x", "partition_types": {"ty1": t, "ty2": {"clock": {"tap": 1.0}}}}
    f = Path(tmp) / name
    f.write_text(json.dumps(p))
    return f


RING = {"inst": "cl_i_slg_Q_N_krsp", "origin_um": [544.0, 1261.0], "outline_um": [92.0, 55.0], "orient": "MX"}
HEAD = {"inst": "head0_e2", "origin_um": [60.0, 336.0], "outline_um": [216.0, 216.0], "orient": "R0"}


def test_geom_lists_every_station_relay_and_reset_site_inside_a_ring_core(tmp_path):
    tree = mk_tree(tmp_path / "t")
    p = geom_plan(tmp_path, [RING],
                  st=[{"conn": "bus:krsp", "regs_um": [[306, 468], [605, 1300], [610, 1270]]}],
                  ft=[{"name": "ft0", "regs_um": [[560, 1280]]}],
                  rst={"local_taps_um": [[8.64, 8.64], [600, 1300]], "tap_um": [590, 1262]})
    fs = chk(tree, p)
    assert kinds(fs) == ["GEOM-STATION-IN-CORE"] and len(fs) == 4
    txt = "\n".join(fs + G.check_geom(p))                 # reset.tap_um is a nominal pin-generator input: listed as a WARN, not refused (12-24 COORD)
    for want in ("(605, 1300)", "(610, 1270)", "(560, 1280)", "reset.local_taps_um[1]", "reset.tap_um", "cl_i_slg_Q_N_krsp",
                 "type ty1"):
        assert want in txt
    assert any(x.startswith("WARN GEOM-TAP-UM") and "reset.tap_um" in x for x in G.check_geom(p))
    assert "(306, 468)" not in txt


def test_geom_edges_other_types_and_hard_types_do_not_count(tmp_path):
    tree = mk_tree(tmp_path / "t")
    p = geom_plan(tmp_path, [RING], st=[{"conn": "c", "regs_um": [[544.0, 1280], [636.0, 1280], [600, 1316.0], [600, 1261.0]]}])
    assert chk(tree, p) == []                                   # on the edge = not inside
    raw = json.loads(p.read_text())
    raw["partition_types"]["ty2"]["internal_stations"] = [{"conn": "c", "regs_um": [[600, 1280]]}]   # ty2 has no cores
    p.write_text(json.dumps(raw))
    assert chk(tree, p) == []
    raw["partition_types"]["ty1"]["hard"] = True
    raw["partition_types"]["ty1"]["internal_stations"] = [{"conn": "c", "regs_um": [[600, 1280]]}]
    p.write_text(json.dumps(raw))
    assert chk(tree, p) == []
    assert len(chk(tree, geom_plan(tmp_path, [RING], st=[{"conn": "c", "regs_um": [[543.5, 1280]]}], name="h.json"))) == 0
    assert len([x for x in G.check_geom(geom_plan(tmp_path, [RING], st=[{"conn": "c", "regs_um": [[543.5, 1280]]}], name="h2.json"),
                                        halo=1.0) if x.startswith("FAIL")]) == 1


def test_geom_every_core_refuses_by_default_not_only_cl_names(tmp_path):
    """12-24 COORD (DIE-QC2): a station or flop site inside ANY hard core is refused by default; it was ^cl_ only (the same plan passed or failed by a flag)"""
    tree = mk_tree(tmp_path / "t")
    p = geom_plan(tmp_path, [HEAD, RING], st=[{"conn": "c", "regs_um": [[168.0, 532.0], [605, 1300]]}])
    fs = G.check(tree, p, skip=("ASBUILT", "TAPREBIND"))
    assert [x.split()[1] for x in fs if x.startswith("FAIL")] == ["GEOM-STATION-IN-CORE", "GEOM-STATION-IN-CORE"]
    assert any("head0_e2" in x for x in fs if x.startswith("FAIL")) and any("cl_i_slg" in x for x in fs if x.startswith("FAIL"))
    assert any(x.startswith("LIST GEOM-MODE refuse=every-core strict=no baseline=none") for x in fs)
    assert chk(tree, p, skip=("GEOM",)) == []
    base = geom_plan(tmp_path, [HEAD, RING], st=[{"conn": "c", "regs_um": [[168.0, 532.0], [605, 1300]]}], name="base.json")
    fs = G.check(tree, p, baseline=base, skip=("ASBUILT", "TAPREBIND"))
    assert [x for x in fs if x.startswith("FAIL")] == [] and len([x for x in fs if x.startswith("WARN GEOM-INHERITED type ty1") and "head0_e2" in x or x.startswith("WARN GEOM-INHERITED type ty1") and "cl_i_slg" in x]) == 2       # all inherited
    assert any("baseline=" in x and "inherited=2" in x for x in fs if x.startswith("LIST GEOM-MODE"))
    p2 = geom_plan(tmp_path, [HEAD, RING], st=[{"conn": "c", "regs_um": [[168.0, 532.0], [170.0, 540.0]]}], name="p2.json")
    fs = chk(tree, p2, baseline=base)
    assert len(fs) == 1 and "(170, 540)" in fs[0] and "head0_e2" in fs[0]                       # a new overlap with any core
    assert len(chk(tree, p, baseline=base, strict_cores=True)) == 2                              # strict: inherited ones refused too


def test_geom_named_exceptions_need_a_reason_are_printed_and_recorded(tmp_path):
    tree = mk_tree(tmp_path / "t")
    p = geom_plan(tmp_path, [HEAD], st=[{"conn": "c", "regs_um": [[168.0, 532.0]]}])
    raw = json.loads(p.read_text())
    site = "internal_stations[0:c].regs_um[0]"
    raw["partition_types"]["ty1"]["station_in_core_exceptions"] = [{"site": site, "core": "head0_e2", "reason": "relay sits over the macro keepout, owner ruling 12-24"}]
    p.write_text(json.dumps(raw))
    fs = G.check(tree, p, skip=("ASBUILT", "TAPREBIND", "SCHEMA"))
    assert [x for x in fs if x.startswith("FAIL")] == []
    assert any(x.startswith("WARN GEOM-EXCEPTION type ty1") and "owner ruling" in x for x in fs)                 # printed
    assert any(x.startswith("LIST GEOM-MODE") and "exceptions=1" in x for x in fs)                               # and in the mode line the record keeps
    rec = G.pre_record(p, None, None, None, (), fs)
    assert rec["geom_mode"].startswith("GEOM-MODE refuse=every-core") and "exceptions=1" in rec["geom_mode"]
    raw["partition_types"]["ty1"]["station_in_core_exceptions"][0]["reason"] = " "
    p.write_text(json.dumps(raw))
    fs = G.check(tree, p, skip=("ASBUILT", "TAPREBIND", "SCHEMA"))
    assert any(x.startswith("FAIL GEOM-EXCEPTION") and "no reason" in x for x in fs) and any(x.startswith("FAIL GEOM-STATION-IN-CORE") for x in fs)
    raw["partition_types"]["ty1"]["station_in_core_exceptions"] = [{"site": site, "core": "other_core", "reason": "x"}]     # another core: no exemption
    p.write_text(json.dumps(raw))
    fs = G.check(tree, p, skip=("ASBUILT", "TAPREBIND", "SCHEMA"))
    assert any(x.startswith("FAIL GEOM-STATION-IN-CORE") for x in fs) and any(x.startswith("WARN GEOM-EXCEPTION-UNUSED") for x in fs)


def test_cli_strict_cores_flag(tmp_path):
    tree = mk_tree(tmp_path / "t")
    p = geom_plan(tmp_path, [HEAD], st=[{"conn": "c", "regs_um": [[168.0, 532.0]]}])
    me = Path(G.__file__)
    r = subprocess.run([sys.executable, "-I", str(me), "check", "--tree", str(tree), "--plan", str(p), "--skip", "ASBUILT", "--skip", "TAPREBIND"], capture_output=True, text=True)
    assert r.returncode == 1 and "GEOM-STATION-IN-CORE" in r.stdout and "GEOM-MODE" in r.stdout          # refused by default now, mode printed
    base = geom_plan(tmp_path, [HEAD], st=[{"conn": "c", "regs_um": [[168.0, 532.0]]}], name="b.json")
    r = subprocess.run([sys.executable, "-I", str(me), "check", "--tree", str(tree), "--plan", str(p), "--baseline-plan", str(base), "--skip", "ASBUILT", "--skip", "TAPREBIND"],
                       capture_output=True, text=True)
    assert r.returncode == 0 and "GEOM-INHERITED" in r.stdout
    r = subprocess.run([sys.executable, "-I", str(me), "check", "--tree", str(tree), "--plan", str(p), "--baseline-plan", str(base), "--strict-cores", "--skip", "ASBUILT", "--skip", "TAPREBIND"],
                       capture_output=True, text=True)
    assert r.returncode == 1 and "GEOM-STATION-IN-CORE" in r.stdout


def test_tools_sys_path_insert_resolves_imports_in_that_dir(tmp_path):
    """TOOLS-CONVERGE-1116: ca_region_table does sys.path.insert(tools/s81_head) and imports tools/s81_head/fallback_land.py; a
    different tools/die_plan/fallback_land.py of the same name must not be the one its attributes are checked against."""
    import plan_gate_pre as G
    dp = tmp_path / "tools" / "die_plan"
    sh = tmp_path / "tools" / "s81_head"
    dp.mkdir(parents=True)
    sh.mkdir(parents=True)
    (dp / "fallback_land.py").write_text("def other():\n    return 1\n")
    (sh / "fallback_land.py").write_text("CYC = 3\n\ndef part_boxes(p):\n    return p\n")
    (dp / "ca_region_table.py").write_text(
        "import sys\nfrom pathlib import Path\nsys.path.insert(0, str(Path(__file__).resolve().parents[1] / \"s81_head\"))\n"
        "import fallback_land as F\n\ndef f(p):\n    return F.part_boxes(p), F.CYC\n")
    assert G.check_tools(str(tmp_path)) == []
    (sh / "fallback_land.py").write_text("CYC = 3\n")          # a real miss in the dir it imports from is still found
    assert any("part_boxes" in x for x in G.check_tools(str(tmp_path)))


def test_probe_timeout_scales_with_plan_and_load(tmp_path):
    """S81-DIE-R3 11-19: no fixed 180 s: plan size and host load scale it; the env setting wins"""
    small = tmp_path / "p.json"; small.write_text("{}")
    big = tmp_path / "big.json"; big.write_bytes(b" " * 50_000_000)
    assert G.probe_timeout(str(small), env={}, load=0, ncpu=96) == pytest.approx(180, abs=1)
    assert G.probe_timeout(str(big), env={}, load=0, ncpu=96) == pytest.approx(180 + 20 * 50, abs=1)
    assert G.probe_timeout(str(small), env={}, load=290, ncpu=96) == pytest.approx(180 * 290 / 96, abs=1)
    assert G.probe_timeout(None, env={}, load=10, ncpu=96) == pytest.approx(180, abs=1)
    assert G.probe_timeout(str(big), env={"OT_PLAN_GATE_PRE_PROBE_S": "900"}, load=290, ncpu=96) == 900
    assert G.probe_timeout(str(small), env={"OT_PLAN_GATE_PRE_PROBE_S": "junk"}, load=0, ncpu=96) == pytest.approx(180, abs=1)

def _ss_sidecar(settle, raw):
    return {"count_aligned": {"root_settle_cycles": settle},
            "collector": {"root": "r", "boot_budget": {"ring_train_max_cycles": 21, "raw_reset_release_max_cycles": raw,
                                                        "local_registered_depths": {"r": 21, "a": 5}},
                          "edges": [{"src": "a", "dst": "r", "seam": True, "boot_transport_extra_cycles": 3}]}}


def test_start_settle_bound_matches_collector_model():
    # a: raw + 21 + 5; root: max(raw + 21, a + (21 train over a seam)) + 21
    assert G.start_settle_bound(_ss_sidecar(64, 331), 331) == 331 + 21 + 5 + 21 + 21
    assert G.start_settle_bound({}, 331) is None


def test_start_settle_is_fail_no_date_switch(tmp_path):
    sc = tmp_path / "sc.json"
    sc.write_text(json.dumps(_ss_sidecar(64, 331)))
    for day in ("2026-11-24", "2026-11-25", "2030-01-01"):
        got = G.check_startsettle(str(tmp_path), "unused", str(sc), None, today=day, max_release=331)
        assert got and all(w.startswith("FAIL START-SETTLE") for w in got)
    assert not hasattr(G, "START_SETTLE_STRICT_FROM") and G.START_SETTLE_LEVEL == "FAIL"
    sc.write_text(json.dumps(_ss_sidecar(422, 354)))
    assert G.check_startsettle(str(tmp_path), "unused", str(sc), None, today="2026-11-25", max_release=354)[0].startswith("PASS START-SETTLE root_settle_cycles 422 >= ready bound")
    stale = G.check_startsettle(str(tmp_path), "unused", str(sc), None, today="2026-11-25", max_release=331)
    assert any("raw_reset_release_max_cycles 354 != plan max release 331" in w for w in stale)


def test_gendry_cmd_hard_wrapper_1124(tmp_path):
    """GENDRY-HARDWRAP-1124 (KV-ALLFIX kv3_phy_v1): a hard type is dry-generated as a kit-rtl hard wrapper, like the wave."""
    plan = tmp_path / "plan.json"
    plan.write_text("{}")
    kf = tmp_path / "kit_rtl.f"
    hard = G.gendry_cmd(tmp_path, plan, "kv3_phy_v1", tmp_path / "o", None, kf, True)
    assert hard[hard.index("--hard-wrappers") + 1] == "kv3_phy_v1"
    assert "--kit-rtl" in hard
    soft = G.gendry_cmd(tmp_path, plan, "kv3_pv", tmp_path / "o", None, kf)
    assert "--hard-wrappers" not in soft
    native = G.gendry_cmd(tmp_path, plan, "kv3_phy_v1", tmp_path / "o", None, None, True)
    assert "--hard-wrappers" not in native            # gen refuses a hard wrapper without --kit-rtl


def test_start_settle_refuses_a_plan_cut_before_the_reset_solve(tmp_path, monkeypatch):
    """S81 T27 12-25: a plan without its die reset relays gave release 259 (real 460) with 577 partitions not reached"""
    import reset_tree as RT
    sc, plan = tmp_path / "sc.json", tmp_path / "plan.json"
    sc.write_text(json.dumps(_ss_sidecar(422, 354)))
    plan.write_text(json.dumps(dict(reset=dict(release="wavefront"))))
    monkeypatch.setattr(G, "_shared_plan", lambda *a: object())
    monkeypatch.setattr(RT, "wavefront", lambda P: True)
    W = dict(max_release=354, unreachable=[], long_hops=[])
    monkeypatch.setattr(RT, "wf_plan", lambda P: W)
    run = lambda: G.check_startsettle(str(tmp_path), str(plan), str(sc), None)
    assert run()[0].startswith("PASS START-SETTLE")
    W.update(unreachable=["s_1", "s_2"], long_hops=["x"])
    got = run()
    assert len(got) == 1 and got[0].startswith("FAIL START-SETTLE 2 partition(s) are not reached")


def test_start_settle_pass_is_named_and_recorded(tmp_path):
    """PREGAP 11-29: a passing START-SETTLE prints a PASS line with its numbers; pre_record carries it as passes; the levels digest moves with a level"""
    sc = tmp_path / "sc.json"
    sc.write_text(json.dumps(_ss_sidecar(422, 354)))
    got = G.check_startsettle(str(tmp_path), "unused", str(sc), None, max_release=354)
    assert len(got) == 1 and got[0].startswith("PASS START-SETTLE root_settle_cycles 422 >= ready bound")
    assert "raw_reset_release_max_cycles 354 == plan max release 354" in got[0]
    rec = G.pre_record("/nonexistent/plan.json", None, None, None, [], got)
    assert rec["passes"] == got and rec["result"] == "PASS" and rec["levels"] == G.gate_levels_sig()


def test_gate_levels_sig_changes_on_promotion(monkeypatch):
    before = G.gate_levels_sig()
    monkeypatch.setattr(G, "HALOCORNER_LEVEL", "FAIL" if G.HALOCORNER_LEVEL != "FAIL" else "WARN")
    assert G.gate_levels_sig() != before


def test_missing_optional_seat_receipt_allows_bind_report(tmp_path):
    plan = tmp_path / "plan.json"
    plan.write_text("{}")
    (tmp_path / "provenance_bind.json").write_text('{"plan_sha256":"a stale plan"}')
    assert not G.seat_bind_is_of_plan(plan, tmp_path)

    digest = G.hashlib.sha256(plan.read_bytes()).hexdigest()
    (tmp_path / "bind_report.json").write_text(json.dumps({"plan_sha256": digest}))
    assert G.seat_bind_is_of_plan(plan, tmp_path)


def _stale_sidecar():
    """the stale KV-AREA sidecar: release 414, settle 763 = 414 + 21 ring train + 328 root depth (the e17 / base lineage numbers)"""
    return {"count_aligned": {"root_settle_cycles": 763},
            "collector": {"root": "r", "boot_budget": {"ring_train_max_cycles": 21, "raw_reset_release_max_cycles": 414,
                                                        "local_registered_depths": {"r": 328}}, "edges": []}}


def test_stale_414_763_sidecar_passes_its_own_plan_and_fails_the_3916_plan(tmp_path):
    sc = tmp_path / "sc.json"
    sc.write_text(json.dumps(_stale_sidecar()))
    assert G.start_settle_bound(_stale_sidecar(), 414) == 763 and G.start_settle_bound(_stale_sidecar(), 447) == 796
    assert G.check_startsettle(str(tmp_path), "unused", str(sc), None, max_release=414)[0].startswith("PASS START-SETTLE root_settle_cycles 763 >= ready bound 763")
    got = G.check_startsettle(str(tmp_path), "unused", str(sc), None, max_release=447)         # the plain 3916 plan: release 447, bound 796
    assert any("root_settle_cycles 763 < ready bound 796" in w for w in got)
    assert any("raw_reset_release_max_cycles 414 != plan max release 447" in w for w in got)
    assert all(w.startswith("FAIL") for w in got)


def test_verify_record_refuses_a_pre_json_of_another_plan(tmp_path):
    a, b = tmp_path / "plan_e17.json", tmp_path / "plan_3916.json"
    a.write_text('{"x": 1}')
    b.write_text('{"x": 2}')
    rec = G.pre_record(str(a), None, None, None, [], ["PASS START-SETTLE root_settle_cycles 763 >= ready bound 763"])
    assert G.verify_record(rec, str(a)) == []                                  # its own plan: accepted
    bad = G.verify_record(rec, str(b))                                          # copied into the 3916 chain: refused
    assert len(bad) == 1 and bad[0].startswith("FAIL PRE-STALE") and "this plan is" in bad[0]
    assert G.verify_record({"result": "PASS"}, str(b))[0].startswith("FAIL PRE-STALE pre.json carries no plan_sha256")   # unstamped
    failed = dict(rec, result="FAIL")
    assert any("not PASS" in x for x in G.verify_record(failed, str(a)))
    assert G.verify_record(None, str(a))[0].startswith("FAIL PRE-STALE")


def test_verify_subcommand_exit_codes(tmp_path, capsys):
    a, b = tmp_path / "a.json", tmp_path / "b.json"
    a.write_text('{"x": 1}')
    b.write_text('{"x": 2}')
    j = tmp_path / "pre.json"
    j.write_text(json.dumps({"plan_sha256": G.file_sha(str(a)), "result": "PASS"}))
    assert G.main(["verify", "--json", str(j), "--plan", str(a)]) == 0
    assert G.main(["verify", "--json", str(j), "--plan", str(b)]) == 1
    assert "PRE-VERIFY FAIL" in capsys.readouterr().out
    assert G.main(["verify", "--json", str(tmp_path / "none.json"), "--plan", str(a)]) == 1


# ---- RELAYNAMES 12-24 (COORD): the bind-time twin of gen_phys's "native reset requires unique explicit relay names/nets"
def test_relaynames_names_the_colliding_row_and_clean_types_pass(monkeypatch):
    import relay_names_check as RN
    seen = []

    def fake(raw, tn, P=None):
        seen.append(tn)
        return ["NAMES %s: relay instance name u_rrl_841 used 2 times (kinds tap, stand-in)" % tn] if tn == "bad" else []
    monkeypatch.setattr(RN, "check_relay_names", fake)
    raw = {"partition_types": {"bad": {"reset": {"x": 1}}, "ok": {"reset": {"x": 1}}, "hard1": {"hard": True, "reset": {"x": 1}}, "noreset": {}}}
    fs = G.check_relay_names_types(raw)
    assert fs == ["FAIL RELAYNAMES NAMES bad: relay instance name u_rrl_841 used 2 times (kinds tap, stand-in)"] and sorted(seen) == ["bad", "ok"]
    assert G.check_relay_names_types(raw, {"ok"}) == []                          # scope: only the selected types
    monkeypatch.setattr(RN, "check_relay_names", lambda r, t, P=None: (_ for _ in ()).throw(KeyError("boom")))
    assert G.check_relay_names_types(raw, {"ok"})[0].startswith("FAIL RELAYNAMES-UNCHECKED type ok: KeyError")


def test_relaynames_is_wired_into_the_pre_and_listed_as_a_class():
    src = Path(G.__file__).read_text()
    assert "RELAYNAMES" in G.CLASSES and "findings += check_relay_names_types(_load(plan) or {}, _SCOPE, tree, plan)" in src


def _wavefront_plan(tmp_path):
    raw = json.loads((Path(G.__file__).parent / "examples/tiny_plan.json").read_text())
    raw.setdefault("reset", {})["release"] = "wavefront"
    p = tmp_path / "w.json"
    p.write_text(json.dumps(raw))
    return raw, p


@pytest.mark.parametrize("twice", [False, True])
def test_relaynames_reads_the_shared_plan_and_says_what_one_plan_per_type_says(tmp_path, monkeypatch, twice):
    """RELAYNAMES-FAST 12-25: 127 QC types solved the die wavefront 127 times (9,795 s)"""
    import reset_tree as RT
    raw, p = _wavefront_plan(tmp_path)
    todo = sorted(tn for tn, t in raw["partition_types"].items() if not t.get("hard") and t.get("reset"))
    assert len(todo) > 1
    solves, real, one = [], RT._solve_wavefront, RT.for_type_uncached
    monkeypatch.setattr(RT, "_solve_wavefront", lambda P: ("wf_solve" in P.__dict__.get("_reset_tree_cache", {}) or solves.append(1)) and False or real(P))

    def tree_of(P, tn, reach=None):
        t = one(P, tn, reach)
        return dict(t, relays=t["relays"] + [dict(t["relays"][0], kind="stand_in")]) if twice and tn == todo[-1] else t
    monkeypatch.setattr(RT, "for_type_uncached", tree_of)
    monkeypatch.setenv("OT_RESET_POOL_J", "1")
    runs = {}
    for name, kw in (("fresh", {}), ("shared", dict(tree=str(tmp_path), plan=p))):
        RT.cache_clear(); G._PLAN_OBJ.clear(); solves.clear()
        runs[name] = (G.check_relay_names_types(raw, None, **kw), len(solves))
    assert runs["shared"][0] == runs["fresh"][0] and runs["shared"][1] == 1 and runs["fresh"][1] == len(todo)
    assert sum(f"NAMES {todo[-1]}: relay" in f and f.startswith("FAIL") for f in runs["shared"][0]) == (2 if twice else 0)
    assert os.getcwd() != str(tmp_path)
    monkeypatch.setenv("OT_RESET_TREE_CACHE", "0")                                # nothing is cached: every type on its own Plan, same findings
    G._PLAN_OBJ.clear()
    assert G.check_relay_names_types(raw, None, tree=str(tmp_path), plan=p) == runs["fresh"][0]


# ---- COORD 12-24 review of #1119
def test_inherited_needs_the_same_position_a_moved_site_refuses(tmp_path):
    tree = mk_tree(tmp_path / "t")
    base = geom_plan(tmp_path, [HEAD], st=[{"conn": "c", "regs_um": [[168.0, 532.0]]}], name="b.json")
    moved = geom_plan(tmp_path, [HEAD], st=[{"conn": "c", "regs_um": [[170.0, 532.0]]}], name="m.json")      # same name, same core, 2 um away
    fs = G.check(tree, moved, baseline=base, skip=("ASBUILT", "TAPREBIND"))
    assert [x for x in fs if x.startswith("FAIL GEOM-STATION-IN-CORE")] and not [x for x in fs if "GEOM-INHERITED" in x]
    same = G.check(tree, base, baseline=base, skip=("ASBUILT", "TAPREBIND"))
    assert [x for x in same if x.startswith("WARN GEOM-INHERITED type ty1") and "(168, 532)" in x and "head0_e2" in x] and not [x for x in same if x.startswith("FAIL")]


def test_geom_scope_refuses_only_types_inside_types(tmp_path):
    tree = mk_tree(tmp_path / "t")
    p = geom_plan(tmp_path, [HEAD], st=[{"conn": "c", "regs_um": [[168.0, 532.0]]}])
    raw = G.geom_overlaps(json.loads(p.read_text()))
    assert raw and raw[0][0] == "ty1"
    unscoped = G.check_geom(p)
    assert [x for x in unscoped if x.startswith("FAIL GEOM-STATION-IN-CORE")]
    other = G.check_geom(p, scope={"someother"})
    assert not [x for x in other if x.startswith("FAIL")] and [x for x in other if x.startswith("WARN GEOM-STATION-IN-CORE type ty1") and "not refused in this scope" in x]
    assert [x for x in G.check_geom(p, scope={"ty1"}) if x.startswith("FAIL GEOM-STATION-IN-CORE")]
    assert "findings += check_geom(plan, halo, strict_cores, baseline, scope=_SCOPE)" in Path(G.__file__).read_text()


def test_relaynames_unbuildable_tree_is_an_error_no_relays_is_a_printed_warn(monkeypatch):
    import relay_names_check as RN
    monkeypatch.setattr(RN, "check_relay_names", lambda r, t, P=None: ["NAMES %s: the reset tree cannot be built: boom" % t] if t == "a" else ["NAMES %s: the reset tree has no relays (the kit stops on that)" % t])
    raw = {"partition_types": {"a": {"reset": {"x": 1}}, "b": {"reset": {"x": 1}}}}
    fs = G.check_relay_names_types(raw)
    assert fs[0].startswith("FAIL RELAYNAMES-UNCHECKED type a:") and fs[1].startswith("WARN RELAYNAMES type b:") and "no relays" in fs[1]


def test_off_switches_relaynames_env_and_skip(tmp_path, monkeypatch):
    tree = mk_tree(tmp_path / "t")
    p = geom_plan(tmp_path, [HEAD], st=[])
    calls = []
    monkeypatch.setattr(G, "check_relay_names_types", lambda raw, scope=None, tree=None, plan=None: calls.append(1) or [])
    monkeypatch.delenv("OT_PRE_RELAYNAMES")
    G.check(tree, p, skip=("ASBUILT", "TAPREBIND"))
    assert calls == [1]
    monkeypatch.setenv("OT_PRE_RELAYNAMES", "off")
    G.check(tree, p, skip=("ASBUILT", "TAPREBIND"))
    assert calls == [1]
    monkeypatch.delenv("OT_PRE_RELAYNAMES")
    G.check(tree, p, skip=("ASBUILT", "TAPREBIND", "RELAYNAMES"))
    assert calls == [1]


def test_tap_um_inside_a_core_is_a_named_warn_not_a_refusal(tmp_path):
    """reset.tap_um / clock.tap_um is the pin generator's nominal input; DIE-QC2 proved the generated pins lie outside u_lane5 on the counted dbs"""
    raw = json.loads(geom_plan(tmp_path, [HEAD], st=[{"conn": "c", "regs_um": [[300.0, 700.0]]}]).read_text())
    ty = raw["partition_types"]["ty1"]
    ty["reset"] = {"tap_um": [168.0, 532.0]}
    p = tmp_path / "tap.json"
    p.write_text(json.dumps(raw))
    ov = G.geom_overlaps(raw)
    assert any(o[1].endswith("tap_um") for o in ov)
    fs = G.check_geom(p)
    assert [x for x in fs if x.startswith("WARN GEOM-TAP-UM type ty1: reset.tap_um")] and not [x for x in fs if x.startswith("FAIL") and "tap_um" in x]


def test_exception_bound_to_xy_and_db_sha_and_tap_um_names_are_exact(tmp_path):
    tree = mk_tree(tmp_path / "t")
    p = geom_plan(tmp_path, [HEAD], st=[{"conn": "c", "regs_um": [[168.0, 532.0]]}])
    raw = json.loads(p.read_text())
    site = "internal_stations[0:c].regs_um[0]"
    exc = {"site": site, "core": "head0_e2", "reason": "legal on the counted db", "xy": [168.0, 532.0], "db_sha256": "ab" * 32}
    raw["partition_types"]["ty1"]["station_in_core_exceptions"] = [exc]
    p.write_text(json.dumps(raw))
    fs = G.check_geom(p)
    assert not [x for x in fs if x.startswith("FAIL")] and [x for x in fs if x.startswith("WARN GEOM-EXCEPTION type ty1") and "counted db " + "ab" * 32 in x]
    exc["xy"] = [169.0, 532.0]                                     # the site moved: the entry no longer covers it
    p.write_text(json.dumps(raw))
    fs = G.check_geom(p)
    assert [x for x in fs if x.startswith("FAIL GEOM-STATION-IN-CORE")] and [x for x in fs if x.startswith("WARN GEOM-EXCEPTION-UNUSED")]
    exc["xy"] = "x"
    p.write_text(json.dumps(raw))
    assert [x for x in G.check_geom(p) if x.startswith("FAIL GEOM-EXCEPTION") and "xy must be" in x]
    raw["partition_types"]["ty1"].pop("station_in_core_exceptions")
    raw["partition_types"]["ty1"]["internal_stations"] = [{"conn": "c", "regs_um": [[168.0, 532.0]]}]
    # a station whose name merely ends in tap_um is refused (exact names only)
    import re as _re
    src = Path(G.__file__).read_text()
    assert 'if name in ("reset.tap_um", "clock.tap_um"):' in src and 'name.endswith("tap_um")' not in src


def test_exception_xy_compares_both_coordinates_and_needs_exactly_two_values(tmp_path):
    p = geom_plan(tmp_path, [HEAD], st=[{"conn": "c", "regs_um": [[168.0, 532.0]]}])
    raw = json.loads(p.read_text())
    exc = {"site": "internal_stations[0:c].regs_um[0]", "core": "head0_e2", "reason": "legal on the counted db", "xy": [168.0, 533.0]}      # only y differs
    raw["partition_types"]["ty1"]["station_in_core_exceptions"] = [exc]
    p.write_text(json.dumps(raw))
    fs = G.check_geom(p)
    assert [x for x in fs if x.startswith("FAIL GEOM-STATION-IN-CORE")] and [x for x in fs if x.startswith("WARN GEOM-EXCEPTION-UNUSED")]
    exc["xy"] = [168.0, 532.0]
    p.write_text(json.dumps(raw))
    assert not [x for x in G.check_geom(p) if x.startswith("FAIL")]
    for bad in ([168.0, 532.0, 1.0], [168.0], []):
        exc["xy"] = bad
        p.write_text(json.dumps(raw))
        assert [x for x in G.check_geom(p) if x.startswith("FAIL GEOM-EXCEPTION") and "xy must be" in x], bad
