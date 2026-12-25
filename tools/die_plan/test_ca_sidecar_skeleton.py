"""toy (v1) and toy2 fixtures of QCCHECK, copied unmodified into test_data/ca_sidecar_toy/ and test_data/ca_sidecar_toy2/; shape adapted only."""
import json, os, sys, copy
import hashlib, io, tempfile, contextlib, re
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
import ca_sidecar_skeleton as G
src = open(os.path.join(here, "ca_sidecar_skeleton.py")).read()
def adapt(tp, with_cycles):
    pr = tp["part_region"]; ports = [q for l in tp["lanes"] for q in l["ports"]]
    plan = dict(partitions=[dict(name=p) for p in pr],
                ports=[dict(id=q["port"], src=dict(part=q["src"]), dst=dict(part=q["dst"]), width=q["width"], kind=q["kind"]) for q in ports],
                lanes=[dict(id=l["name"], ports=[q["port"] for q in l["ports"]]) for l in tp["lanes"]],
                latency=dict(lanes={l["name"]: dict(clock_landing=l["clock_landing"]) for l in tp["lanes"]}))
    if with_cycles:
        rows = [q["port"] for q in ports if pr[q["src"]] != pr[q["dst"]]]
        plan["clock"] = dict(landing_network=dict(edges=[dict(id="cland_clk__" + x) for x in rows],
                             count_aligned_cycles={q["port"]: q["sched_lat"] for q in ports if q["port"] in rows}))
    return plan, pr
def refused(f):
    try: f(); return False
    except G.GenError: return True
FIXTURES = (("test_data/ca_sidecar_toy", False), ("test_data/ca_sidecar_toy2", True))
# toy2: planted lane-sum defects D7 (one cycle off) and D8 (plan lane landing off), as in run_toy2.py
J = lambda f: json.load(open(os.path.join(here, "test_data/ca_sidecar_toy2", f + ".json")))
plan, pr = adapt(J("toy_plan"), True); tree = J("toy_tree")
p7 = copy.deepcopy(plan); p7["clock"]["landing_network"]["count_aligned_cycles"]["L1__0"] = 2
p8 = copy.deepcopy(plan); p8["latency"]["lanes"]["L3"]["clock_landing"] = 2
p9 = copy.deepcopy(plan); del p9["clock"]["landing_network"]["count_aligned_cycles"]["L3__1"]
# freg / root_settle from the plan (not from arrivals); toy plans have no partition_types -> UNSOLVED
plan0 = adapt(J("toy_plan"), True)[0]
pw = copy.deepcopy(plan0); pw["partition_types"] = {"TA": {"clock": {"landing_ring_wreg": {"buses": ["i"], "freg": True}}}, "TB": {"clock": {"landing_ring_wreg": {"buses": ["i"]}}}}   # TB declares the registered writer WITHOUT freg -> 0
pw["partitions"] = [dict(name=n, type=("TA" if n.startswith("b") else "TB")) for n in pr]
for q in pw["ports"]: q["dst"]["bus"] = "i"
pw["clock"]["landing_network"]["count_aligned_bind"] = {"root_settle_cycles": 88}
sys.path.insert(0, os.environ.get("OT_DIE_PLAN_TOOLS", here))
try:
    import clock_landings  # noqa: F401  (repo tool tree only)
    HAVE_CL = True
except ImportError:
    HAVE_CL = False
want = {"L1__0": 1, "L1__2": 1, "L3__1": 1, "L1__1": 0, "L3__0": 0}      # dst in a b* partition -> freg 1

# ---- end-to-end main(): region_map checks, every arrival-derived value is the string "UNSOLVED", mutants of each guard ----
def mutant(old, new):
    assert src.count(old) == 1, old
    ns = {"__name__": "mut"}; exec(compile(src.replace(old, new), "mut", "exec"), ns); return ns
def run_main(mod, plan, tree, regions, rm_over=None, capture=None):
    d = tempfile.mkdtemp(); rf = os.path.join(d, "regions_in.json"); json.dump(dict(part_region=regions), open(rf, "w"))
    pl = copy.deepcopy(plan)
    pl.setdefault("clock", {})["spine"] = dict(region_map=dict(path="regions_in.json", sha256=hashlib.sha256(open(rf, "rb").read()).hexdigest()[:16], regions=len(set(regions.values()))))
    if rm_over: pl["clock"]["spine"]["region_map"].update(rm_over)
    json.dump(pl, open(d + "/plan.json", "w")); json.dump(tree, open(d + "/tree.json", "w"))
    argv = ["--plan", d + "/plan.json", "--tree", d + "/tree.json", "--plan-root", d, "--out-dir", d + "/out"]
    if capture is not None: json.dump(capture, open(d + "/xy.json", "w")); argv += ["--capture-xy", d + "/xy.json"]
    err = io.StringIO()
    with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(err): rc = mod.main(argv)
    return rc, d + "/out", err.getvalue()
def leaves(x, path=()):
    if isinstance(x, dict):
        for k, v in x.items(): yield from leaves(v, path + (k,))
    elif isinstance(x, list):
        for i, v in enumerate(x): yield from leaves(v, path + (i,))
    else: yield path, x
ARRIVAL_KEYS = {"added_cycles", "root", "pad", "K", "depth", "sched_lat", "tree", "parent", "tree_port", "edge_fall", "origin_part"}
def check_unsolved(out):
    sc = json.load(open(out + "/sidecar_UNSOLVED.json")); n = 0
    for pth, v in leaves(sc):
        if (pth[-1] in ARRIVAL_KEYS or pth == ("count_aligned", "root") or pth[-1] == "freg" or pth[-1] == "root_settle_cycles") and pth[:1] != ("source",):
            assert v == "UNSOLVED", (pth, v); n += 1
    assert n >= 5 * 3 + 3, n          # 5 rows x (added_cycles, K, depth, sched_lat, tree, ...) + regions: the walk really visited arrival fields
    txt = json.dumps(sc)
    for m in re.finditer(r"(?i)solved", txt): assert txt[m.start() - 2:m.start()] == "UN" or txt[m.start() - 2:m.start()] == "un", txt[m.start() - 20:m.end() + 5]
    assert sc["generator"].endswith("(UNSOLVED)") and "status" not in sc
    return sc
plan2, pr2 = adapt(J("toy_plan"), True); tree2 = J("toy_tree")
def accepts(ns, plan, tree, regions, over=None):
    return run_main(ns_mod(ns), plan, tree, regions, over)[0] == 0
class ns_mod:
    def __init__(s, ns): s.main = ns["main"]

# ---- accept cases ----
def test_fixture_rows_and_lane_sum_accepted():
    for fx, with_cycles in FIXTURES:
        J = lambda f: json.load(open(os.path.join(here, fx, f + ".json")))
        tp = J("toy_plan"); plan, pr = adapt(tp, with_cycles); tree = J("toy_tree"); exp = J("planted")["rows_expected"]
        out = G.build(plan, tree, pr); R = out[0]["ports"]
        assert [x["port"] for x in R] == exp, (fx, [x["port"] for x in R])
        assert out[3]["lane_sum"] == ("checked" if with_cycles else "not testable: plan has no landing_network.count_aligned_cycles"), (fx, out[3]["lane_sum"])
def test_freg_root_settle_unsolved_without_partition_types():
    c = G.build(plan0, tree, pr)[0]["count_aligned"]
    assert all(v["freg"] == "UNSOLVED" for v in c["ports"].values()) and c["root_settle_cycles"] == "UNSOLVED"
def test_freg_root_settle_plan_derived():
    if not HAVE_CL: import pytest; pytest.skip("clock_landings not importable from here")
    c = G.build(pw, tree, pr)[0]["count_aligned"]
    assert c["root_settle_cycles"] == 88
    assert {k: v["freg"] for k, v in c["ports"].items()} == want, {k: v["freg"] for k, v in c["ports"].items()}
def test_main_e2e_accepts_and_everything_arrival_derived_is_unsolved():
    rc, out, err = run_main(G, plan2, tree2, pr2); assert rc == 0, err
    sc = check_unsolved(out)
    assert sorted(os.listdir(out)) == ["regions.json", "sidecar_UNSOLVED.json"], os.listdir(out)      # no start_xy without --capture-xy; no "solved" file name
    assert sc["count_aligned"]["root_settle_cycles"] == "UNSOLVED" and all(v["freg"] == "UNSOLVED" for v in sc["count_aligned"]["ports"].values())
def test_capture_accepted_and_written_verbatim():
    # capture: only capture map, keys must be landed-crossing ends, finite points; launch is never written
    ends = sorted({x["src"] for x in out_rows} | {x["dst"] for x in out_rows}) if (out_rows := G.build(plan2, tree2, pr2)[0]["ports"]) else []
    rc, out, err = run_main(G, plan2, tree2, pr2, capture=dict(capture={ends[0]: [1.0, 2.0]})); assert rc == 0, err
    assert json.load(open(out + "/start_xy.json")) == dict(capture={ends[0]: [1.0, 2.0]})

# ---- refuse cases ----
def test_refuse_tree_with_missing_tap_D3():
    for fx, with_cycles in FIXTURES:
        J = lambda f: json.load(open(os.path.join(here, fx, f + ".json")))
        plan, pr = adapt(J("toy_plan"), with_cycles)
        assert refused(lambda: G.build(plan, J("toy_tree_D3"), pr)), "D3"
def test_refuse_D7_cycle_off_by_one():
    assert refused(lambda: G.build(p7, tree, pr)), "D7 sched_lat off by one must be refused"
def test_refuse_D8_lane_landing_off():
    assert refused(lambda: G.build(p8, tree, pr)), "D8 plan lane landing != row sum must be refused"
def test_refuse_cycles_keys_not_rows():
    assert refused(lambda: G.build(p9, tree, pr)), "cycles key set != rows must be refused"
def test_refuse_region_map_guards():
    # region_map guards (exit 2, nothing written)
    for why, over in (("wrong sha", dict(sha256="0" * 16)), ("wrong region count", dict(regions=99)), ("missing path", dict(path="nope.json"))):
        rc, out, err = run_main(G, plan2, tree2, pr2, over); assert rc == 2 and not os.path.exists(out) and "GEN FAIL" in err, (why, rc, err)
def test_refuse_plan_without_region_map():
    # a plan that declares no region_map: nothing is invented
    p0 = copy.deepcopy(plan2); d0 = tempfile.mkdtemp(); json.dump(p0, open(d0 + "/p.json", "w")); json.dump(tree2, open(d0 + "/t.json", "w"))
    with contextlib.redirect_stderr(io.StringIO()): assert G.main(["--plan", d0 + "/p.json", "--tree", d0 + "/t.json", "--plan-root", d0, "--out-dir", d0 + "/o"]) == 2
def test_refuse_non_string_region():
    # region part that is not a string: refused by the string check itself (count override set to the new map's own count so the count check cannot be what refuses it)
    bad_pr = dict(pr2, **{next(iter(pr2)): 3})
    rc, out, err = run_main(G, plan2, tree2, bad_pr, dict(regions=len(set(bad_pr.values())))); assert rc == 2 and "non-string" in err, err
def test_refuse_region_map_extra_partition():
    # region map naming a partition that is not in the plan: refused ("extra"), region count unchanged
    rc, out, err = run_main(G, plan2, tree2, dict(pr2, zz_extra=next(iter(pr2.values())))); assert rc == 2 and "not in the plan" in err, err
def test_refuse_cland_edges_lost():
    # plan cland_clk__ edges that differ from the generated row set (cycles keys still equal the rows, so only the edge check refuses)
    pe = copy.deepcopy(plan2); pe["clock"]["landing_network"]["edges"] = pe["clock"]["landing_network"]["edges"][1:]
    rc, out, err = run_main(G, pe, tree2, pr2); assert rc == 2 and "cland_clk__ edges" in err, err
def test_refuse_cland_edges_extra():
    pe = copy.deepcopy(plan2); pe["clock"]["landing_network"]["edges"].append(dict(id="cland_clk__EXTRA"))
    rc, out, err = run_main(G, pe, tree2, pr2); assert rc == 2 and "cland_clk__ edges" in err, err
def test_refuse_overwrite_existing_out_dir():
    # existing out dir is never overwritten
    dd = tempfile.mkdtemp(); json.dump(plan2, open(dd + "/p.json", "w")); json.dump(tree2, open(dd + "/t.json", "w"))
    with contextlib.redirect_stderr(io.StringIO()) as e5: assert G.main(["--plan", dd + "/p.json", "--tree", dd + "/t.json", "--plan-root", dd, "--out-dir", dd]) == 2
    assert "refusing to overwrite" in e5.getvalue()
def test_refuse_bad_capture():
    ends = sorted({x["src"] for x in out_rows} | {x["dst"] for x in out_rows}) if (out_rows := G.build(plan2, tree2, pr2)[0]["ports"]) else []
    for bad in (dict(capture={ends[0]: [1.0, 2.0]}, launch={}), dict(capture={"nope": [1, 2]}), dict(capture={ends[0]: [1, float("inf")]})):
        rc, out, err = run_main(G, plan2, tree2, pr2, capture=bad); assert rc == 2, (bad, err)
def test_refuse_partition_without_region():
    pl = copy.deepcopy(plan2); pl["partitions"].append(dict(name="zz_new"))
    assert refused(lambda: G.build(pl, tree2, pr2)), "partition without region must be refused"

# ---- MUTANTS (each guard broken in a copy of the source; the planted defect must then be ACCEPTED, proving the tests above are what catch it) ----
def test_mutant_lane_sum_disabled_accepts_D7_D8():
    m = src.replace("if bad: raise GenError(f\"{len(bad)} lanes", "if False: raise GenError(f\"{len(bad)} lanes"); assert m != src
    ns = {}; exec(compile(m, "mut", "exec"), ns)
    for p in (p7, p8): ns["build"](p, tree, pr)
def test_mutant_same_region_skip_removed_changes_rows():
    m1 = src.replace("if pr[s] == pr[d]: continue", "pass"); ns1 = {}; exec(compile(m1, "mut1", "exec"), ns1)
    assert [x["port"] for x in ns1["build"](*(adapt(J("toy_plan"), False)[0], tree, pr))[0]["ports"]] != J("planted")["rows_expected"]
def _unsolved_mutant_caught(old, new_):
    m = mutant(old, new_)
    rc, out, err = run_main(ns_mod(m), plan2, tree2, pr2)
    try: check_unsolved(out)
    except AssertionError: return True
    return False
def test_mutant_added_cycles_number():
    assert _unsolved_mutant_caught('added_cycles=UNSOLVED))', 'added_cycles=0))'), "MUTANT added_cycles=0 survived"
def test_mutant_sched_lat_number():
    assert _unsolved_mutant_caught('K=UNSOLVED, depth=UNSOLVED, sched_lat=UNSOLVED', 'K=UNSOLVED, depth=UNSOLVED, sched_lat=1'), "MUTANT sched_lat=1 survived"
def test_mutant_root_number():
    assert _unsolved_mutant_caught('root=UNSOLVED, pad=UNSOLVED,', 'root=0, pad=UNSOLVED,'), "MUTANT root=0 survived"
def test_mutant_parent_number():
    assert _unsolved_mutant_caught('regions={x: dict(parent=UNSOLVED,', 'regions={x: dict(parent=7,'), "MUTANT parent=7 survived"
def test_mutant_region_sha_guard():
    m = mutant('if not sha(f).startswith(str(rm["sha256"])): raise GenError', 'if False: raise GenError')
    assert accepts(m, plan2, tree2, pr2, dict(sha256="0" * 16)), "region_map sha guard mutant must accept a wrong sha"
def test_mutant_region_count_guard():
    m = mutant('if len(set(pr.values())) != int(rm["regions"]): raise GenError', 'if False: raise GenError')
    assert accepts(m, plan2, tree2, pr2, dict(regions=99)), "region count guard mutant must accept a wrong count"
def test_mutant_tree_tap_guard():
    m = mutant('if notap: raise GenError', 'if False: raise GenError')
    t3 = J("toy_tree_D3"); assert refused(lambda: G.build(plan2, t3, pr2)) and m["build"](plan2, t3, pr2), "tree-tap guard mutant must accept the D3 tree"
def test_mutant_region_coverage_guard():
    m = mutant('if lost: raise GenError', 'if False: raise GenError'); pl = copy.deepcopy(plan2); pl["partitions"].append(dict(name="zz_new"))
    tz = copy.deepcopy(tree2); tz["taps"].append(dict(tz["taps"][0], part="zz_new"))
    assert refused(lambda: G.build(pl, tz, pr2)) and m["build"](pl, tz, pr2), "region-coverage guard mutant must accept a partition without region"
def test_mutants_freg_root_settle_all_caught():
    # freg / root_settle mutants (clock_landings importable only from the repo tool tree)
    if not HAVE_CL: import pytest; pytest.skip("clock_landings not importable from here")
    for old, new_ in (("return 1 if (w and w.get(\"freg\")) else 0", "return 0"), ("return 1 if (w and w.get(\"freg\")) else 0", "return 1"),
                      ("return 1 if (w and w.get(\"freg\")) else 0", "return 1 if w else 0"), ("w = CL.ring_write_reg(plan, ptype[d[\"part\"]], d[\"bus\"])", "w = CL.ring_write_reg(plan, ptype[port[\"src\"][\"part\"]], d[\"bus\"])"),
                      ("return v if isinstance(v, int) and not isinstance(v, bool) else UNSOLVED", "return UNSOLVED"),
                      ("return v if isinstance(v, int) and not isinstance(v, bool) else UNSOLVED", "return 88"),
                      ("if not plan.get(\"partition_types\"): return UNSOLVED", "if False: return UNSOLVED")):
        mm = mutant(old, new_)
        try: got = mm["build"](pw, tree, pr)[0]["count_aligned"]; ok = (got["root_settle_cycles"] == 88 and {k: v["freg"] for k, v in got["ports"].items()} == want
                                                   and (lambda g: g["root_settle_cycles"] == "UNSOLVED" and all(v["freg"] == "UNSOLVED" for v in g["ports"].values()))(mm["build"](plan0, tree, pr)[0]["count_aligned"]))
        except Exception: ok = False
        assert not ok, ("freg/root_settle mutant survived", new_)
