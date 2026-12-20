"""regen_kit_context.py (CLOSURE-QC-STAGE 12-19): regenerate constraint.sdc / sdc_lint.json / core_taps_ff.sdc of a swept kit with the
kit generator's own functions, and check the clock-tap latencies against the routed database's SDC.

Fixture: the repository's examples/s81_pair plan, type "fa", given one early core tap (u_c, 430/350 ps) and one forwarded edge clock
(fclk_in_i with TT/FF source latencies): a REAL plan through the REAL generator (gen_phys.sdc / core_tap_ff_sdc /
edge_clock_latency_tcl / sdc_lint.kit_context), so the TT SDC and the FF overlay are the generator's text.  The "database SDC" is built
in the test from the generated overlay (what a routed database's post-route SDC holds: the FF values) and is a duck-typed stand-in, not
a real 6_final.sdc.  UNRUN here: any real QC / S81 / HEAD / KV database (README test 8, the live path, is an owner/lane step before merge)."""
import copy
import json
import re
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import gen_phys as G  # noqa: E402
import kitless as KL  # noqa: E402
import regen_kit_context as R  # noqa: E402
import schema as S  # noqa: E402
import sdc_lint  # noqa: E402
from test_corelat import pair_with_core  # noqa: E402

SL = {"tt": {"early": 158.1, "late": 163.5}, "ff": {"early": 123.0, "late": 127.5}, "basis": "fixture"}
TN = "fa"


def raw_plan(edge=True, core=True):
    raw = pair_with_core(430, 350)
    t = raw["partition_types"][TN]
    if core:
        t["hard_cores"] = [{"inst": "u_c", "origin_um": [100.0, 700.0], "outline_um": [300.0, 400.0]}]
    else:
        t["clock"].pop("core_taps")
        t["clock"].pop("taps")
    if edge:
        x, y = t["clock"]["tap_um"]
        t["clock"]["edge_clocks"] = [{"port": "fclk_in_i", "tap_um": [x + 17.28, y + 8.64], "source_latency_ps": copy.deepcopy(SL)}]
    return raw


@pytest.fixture
def plan(tmp_path):
    p = tmp_path / "plan.json"
    p.write_text(json.dumps(raw_plan()))
    return p


def run(plan, out, db=None, strict=False):
    rc, rep, msgs = R.regen(plan, TN, out, db, strict)
    return rc, rep, "\n".join(msgs)


def gen_texts(plan):
    P = S.Plan(json.loads(Path(plan).read_text()))
    tt = G.sdc(P, TN, G.type_pins(P, TN))
    ff = G.core_tap_ff_sdc(P, TN) + G.edge_clock_latency_tcl(P, TN, "ff")
    return P, tt, ff


def db_sdc(plan, tmp_path, edit=None, ck_extra=(), extra=""):
    """a routed database's post-route SDC stand-in: the clock list of the generated context + the FF overlay latencies (+ vclk TT)"""
    P, tt, ff = gen_texts(plan)
    ctx = sdc_lint.kit_context(P, TN)
    ports = " ".join(ctx["clock_ports"] + list(ck_extra))
    text = "create_clock -name clk -period 833.0 [get_ports {%s}]\n" % ports + ff + extra
    if edit:
        text = edit(text)
    f = tmp_path / "6_final.sdc"
    f.write_text(text)
    return f


# ---- 1 equality contract: the three files are what write_type_kit writes into a real kit ----
def test_equals_write_type_kit_files(plan, tmp_path):
    P = S.Plan(json.loads(plan.read_text()))
    kit = Path(G.write_type_kit(P, TN, tmp_path / "kit", [], trial=True))
    rc, rep, _ = run(plan, tmp_path / "out")
    assert rc == 0, rep
    for f in ("constraint.sdc", "sdc_lint.json", "core_taps_ff.sdc"):
        assert (tmp_path / "out" / f).read_bytes() == (kit / f).read_bytes(), f
    ov = (tmp_path / "out" / "core_taps_ff.sdc").read_text()
    assert "[get_clocks fclk_in_i]" in ov and "-147.5000 [get_ports clk_c0]" in ov     # the edge-clock block is part of the overlay
    assert rep["insertion_ff_ps"] == 202.5 and "current_design" not in (tmp_path / "out" / "constraint.sdc").read_text()


def test_type_without_overlay_writes_none_and_removes_a_stale_one(tmp_path):
    p = tmp_path / "plan.json"
    p.write_text(json.dumps(raw_plan(edge=False, core=False)))
    out = tmp_path / "out"
    out.mkdir()
    (out / "core_taps_ff.sdc").write_text("# stale\n")
    P = S.Plan(json.loads(p.read_text()))
    assert "OT_CORE_TAP_CORNER_FILE" not in G.sdc(P, TN, G.type_pins(P, TN))
    rc, rep, _ = run(p, out)
    assert rc == 0 and not (out / "core_taps_ff.sdc").exists() and "core_taps_ff.sdc" not in rep["files"]


# ---- the parser: every form the generator emits, and fail-closed on the others ----
def test_parser_reads_the_generator_forms():
    t = ("set_clock_latency -source -clock clk -147.5000 [get_ports clk_c0]\n"
         "set_clock_latency -source -early 123.0000 [get_clocks fclk_in_i]\n"
         "set_clock_latency -source -late -clock clk 5.0000 [get_ports {clk_a clk_b}]\n"
         "set_clock_latency -source -early -clock [get_clocks {clk}] -1.2500 [get_ports {clk_d}]\n"
         "set_clock_latency -source 250.0000 [get_clocks vclk]\n# set_clock_latency -source 9 [get_ports zz]\n")
    r = R.parse_latency(t)
    assert r.n_source == 5 and r.n_parsed == 5 and not r.unparsed
    assert r.values[("port", "clk_c0")] == {"early": -147.5, "late": -147.5}
    assert r.values[("clock", "fclk_in_i")] == {"early": 123.0}
    assert r.values[("port", "clk_b")] == {"late": 5.0} and r.values[("port", "clk_d")] == {"early": -1.25}
    assert r.values[("clock", "vclk")] == {"early": 250.0, "late": 250.0}


@pytest.mark.parametrize("line", [
    "set_clock_latency -source -early -clock clk -147.5 [get_ports $tap]",
    "set_clock_latency -source -early -clock clk -147.5 [get_ports [list a b]]",
    "set_clock_latency -source -early -rise -147.5 [get_ports a]",
    "set_clock_latency -source -early -147.5 {a b}",
    "foreach p {a b} {set_clock_latency -source -early -1.0 [get_ports $p]}",
    "set_clock_latency -source -early -1.0 -2.0 [get_ports a]",
    "set_clock_latency -source -early -1.0 [get_ports a*]"])
def test_parser_never_drops_an_unknown_form(line):
    r = R.parse_latency(line + "\n")
    assert r.n_source == 1 and r.n_parsed == 0 and r.unparsed == [line]


def test_continuation_lines_are_joined():
    r = R.parse_latency("set_clock_latency -source -early \\\n  -3.0 [get_ports a]\n")
    assert r.values == {("port", "a"): {"early": -3.0}} and not r.unparsed


# ---- 2 stale plan: the database has a tap / a clock port the plan does not ----
def test_database_with_one_more_tap_port_is_exit_7_missing_and_names_it(plan, tmp_path):
    extra = "set_clock_latency -source -clock clk -140.0000 [get_ports clk_c1]\n"
    rc, rep, out = run(plan, tmp_path / "out", db_sdc(plan, tmp_path, extra=extra))
    assert rc == 7 and "REGEN MISSING: port:clk_c1" in out and "REGEN PASS" not in out
    assert any("clk_c1" in k for k in rep["db_sdc"]["missing_in_generated"])


def test_database_with_one_more_clock_port_only_is_exit_7_missing_and_names_it(plan, tmp_path):
    """latencies equal to the plan, only the create_clock list differs: must not stay green on latency equality alone"""
    rc, rep, out = run(plan, tmp_path / "out", db_sdc(plan, tmp_path, ck_extra=["clk_c1"]))
    assert rc == 7 and rep["db_sdc"]["clk_ports_db_not_in_ctx"] == ["clk_c1"] and rep["db_sdc"]["n_latency_diff"] == 0
    assert "clk_c1" in out and "REGEN PASS" not in out


def test_database_missing_a_generated_tap_is_exit_7_missing(plan, tmp_path):
    f = db_sdc(plan, tmp_path, edit=lambda t: t.replace("set_clock_latency -source -clock clk -147.5000 [get_ports clk_c0]\n", ""))
    rc, rep, out = run(plan, tmp_path / "out", f)
    assert rc == 7 and "REGEN MISSING: port:clk_c0.early in the regenerated SDC" in out


# ---- 3 latency difference: exact, no rounding ----
def test_a_tenth_of_a_picosecond_is_exit_4(plan, tmp_path):
    f = db_sdc(plan, tmp_path, edit=lambda t: t.replace("-147.5000 [get_ports clk_c0]", "-147.6000 [get_ports clk_c0]"))
    rc, rep, out = run(plan, tmp_path / "out", f)
    assert rc == 4 and "port:clk_c0.early" in rep["db_sdc"]["latency_diff"] and "REGEN PASS" not in out


def test_equal_database_passes_and_counts_what_it_compared(plan, tmp_path):
    rc, rep, out = run(plan, tmp_path / "out", db_sdc(plan, tmp_path))
    assert rc == 0 and rep["db_sdc"]["n_latency_diff"] == 0 and rep["db_sdc"]["n_compared"] == 4     # clk_c0 early+late, fclk_in_i early+late
    assert rep["latency_reference"] == "generated FF overlay"


# ---- 4 denominator: an unparsed form fails, never PASS with fewer compared ----
def test_unrecognised_latency_form_in_the_database_fails_never_passes(plan, tmp_path):
    f = db_sdc(plan, tmp_path, edit=lambda t: t.replace("[get_ports clk_c0]", "[get_ports $tap]"))
    rc, rep, out = run(plan, tmp_path / "out", f)
    assert rc == 5 and "REGEN UNPARSED: db: parsed 2 of 3" in out and "REGEN PASS" not in out
    assert rep["db_sdc"]["unparsed"]["db"] == ["set_clock_latency -source -clock clk -147.5000 [get_ports $tap]"]


def test_database_with_only_unrecognised_forms_is_parsed_0_of_n(plan, tmp_path):
    f = db_sdc(plan, tmp_path, edit=lambda t: re.sub(r"\[get_(ports|clocks) (\w+)\]", r"[get_\1 [list \2]]", t))
    rc, _rep, out = run(plan, tmp_path / "out", f)
    assert rc == 5 and "parsed 0 of 3" in out and "REGEN PASS" not in out


def test_unrecognised_form_in_the_generated_sdc_fails(plan, tmp_path, monkeypatch):
    real = G.sdc
    monkeypatch.setattr(G, "sdc", lambda P, tn, pins: real(P, tn, pins) + "set_clock_latency -source -early -clock clk -1.0 [get_ports $x]\n")
    rc, _rep, out = run(plan, tmp_path / "out", db_sdc(plan, tmp_path))
    assert rc == 5 and "generated_tt" in out


def test_database_without_a_clock_list_fails(plan, tmp_path):
    f = db_sdc(plan, tmp_path, edit=lambda t: t.split("\n", 1)[1])
    rc, _rep, out = run(plan, tmp_path / "out", f)
    assert rc == 5 and "no create_clock -name clk port list" in out


# ---- gap 3: ports the comparison cannot cover are REPORTED, with a defined exit status ----
def test_tt_only_targets_are_reported_as_not_compared(plan, tmp_path):
    f = db_sdc(plan, tmp_path)
    rc, rep, out = run(plan, tmp_path / "out", f)
    nc = rep["db_sdc"]["not_compared"]
    assert rc == 0 and rep["db_sdc"]["n_not_compared"] == len(nc) == 2 and set(nc) == {"clock:vclk.early", "clock:vclk.late"}
    assert "REGEN PASS (NOT COMPARED 2 latency targets" in out
    rc2, _r, out2 = run(plan, tmp_path / "out2", f, strict=True)
    assert rc2 == 6 and "REGEN FAIL rc=6" in out2 and "NOT COMPARED 2" in out2


def test_strict_does_not_hide_a_real_failure(plan, tmp_path):
    f = db_sdc(plan, tmp_path, ck_extra=["clk_c1"])
    assert run(plan, tmp_path / "out", f, strict=True)[0] == 7


# ---- 5 lint gate ----
def test_a_generated_sdc_failing_sdc_lint_is_exit_1_without_a_pass_line(plan, tmp_path, monkeypatch):
    real = G.sdc
    monkeypatch.setattr(G, "sdc", lambda P, tn, pins: real(P, tn, pins) + "current_design fa\nset_clock_uncertainty 0 [get_clocks clk]\n")
    rc, rep, out = run(plan, tmp_path / "out")
    assert rep["lint_errors"] and rc == 1 and "REGEN PASS" not in out and "REGEN FAIL rc=1" in out


# ---- 6 path safety ----
def test_sink_bins_file_with_dotdot_is_exit_3(tmp_path):
    raw = raw_plan()
    raw["partition_types"][TN]["clock"]["sink_bins_file"] = "../../outside/bins.json"
    p = tmp_path / "plan.json"
    p.write_text(json.dumps(raw))
    rc, _rep, out = run(p, tmp_path / "out")
    assert rc == 3 and "leaves the plan tree" in out and not (tmp_path / "out").exists()


def test_unknown_type_and_missing_db_sdc_are_exit_3(plan, tmp_path):
    assert R.regen(plan, "nope", tmp_path / "o1")[0] == 3
    assert R.regen(plan, TN, tmp_path / "o2", tmp_path / "absent.sdc")[0] == 3


# ---- 7 end to end with kitless --donor ----
def test_kitless_donor_kit_is_byte_equal_with_no_postroute_marker(plan, tmp_path):
    out = tmp_path / "regen"
    assert run(plan, out)[0] == 0
    odb = tmp_path / "6_final.odb"
    odb.write_bytes(b"fixture database")
    sha = KL.sha256_file(odb)
    rec = {"name": "dp_fixture", "corners": {"tt": {"macro_libs": []}, "ff": {"macro_libs": []}}}
    res = KL.build_kit("fixture_unit", odb, sha, tmp_path / "kit", donors=[out], record=rec)
    kit = Path(res["kit"])
    assert not (kit / "POSTROUTE_SDC.json").exists()
    for f in ("constraint.sdc", "sdc_lint.json", "core_taps_ff.sdc"):
        assert (kit / f).read_bytes() == (out / f).read_bytes(), f
    ctx = json.loads((kit / "sdc_lint.json").read_text())
    assert ctx["insertion_ff_ps"] == 202.5 and sdc_lint.ff_binding_errors(kit, ctx) == []
    assert sdc_lint.lint((kit / "constraint.sdc").read_text(), **ctx) == []


# ---- argument parsing (gap 1) ----
def test_cli_accepts_options_before_the_positionals(plan, tmp_path, capsys):
    f = db_sdc(plan, tmp_path)
    assert R.main(["--db-sdc", str(f), str(plan), TN, str(tmp_path / "out")]) == 0
    assert "REGEN PASS (NOT COMPARED 2" in capsys.readouterr().out
    assert R.main([str(plan), TN, str(tmp_path / "out2"), "--db-sdc", str(f), "--strict"]) == 6


# ---- COORD 12-19 (PR #404 live test): bus-bit ports, reverse clock-port check, MISSING as its own class, WINDOW ----
LIVE = ("set_clock_latency -source -early -131.7000  -clock [get_clocks {fclk_in_cland_dn_0}] [get_ports {fclk_in_cland_dn_0[0]}]",
        "set_clock_latency -source -late 0.0000  -clock [get_clocks {fclk_in_cland_dn_0}] [get_ports {fclk_in_cland_dn_0[0]}]")     # strings of the live post


def test_parser_reads_the_live_bus_bit_form():
    r = R.parse_latency("\n".join(LIVE) + "\n")
    assert r.n_source == r.n_parsed == 2 and not r.unparsed
    assert r.values == {("port", "fclk_in_cland_dn_0[0]"): {"early": -131.7, "late": 0.0}}


@pytest.mark.parametrize("sel,names", [
    ("[get_ports {a[0] a[1]}]", ["a[0]", "a[1]"]),
    ("[get_ports {a\\[0\\]}]", ["a[0]"]),
    ("[get_ports a\\[0\\]]", ["a[0]"]),
    ("[get_ports {x[12]}]", ["x[12]"])])
def test_parser_reads_bus_bit_groups_and_escapes(sel, names):
    r = R.parse_latency("set_clock_latency -source -early -clock clk -3.0000 %s\n" % sel)
    assert not r.unparsed and sorted(n for (_k, n) in r.values) == sorted(names)


@pytest.mark.parametrize("sel", ["[get_ports {a[0]*}]", "[get_ports a[$i]]", "[get_ports {a[x]}]", "[get_ports [list a[0]]]",
                                 "[get_ports {a[0] [list b]}]", "[get_ports {a[0]]", "[get_ports a[3]]"])
def test_a_bus_bit_selector_it_cannot_read_stays_unparsed(sel):
    r = R.parse_latency("set_clock_latency -source -early -clock clk -3.0000 %s\n" % sel)
    assert r.n_source == 1 and r.n_parsed == 0 and len(r.unparsed) == 1


def test_one_bit_bus_database_ports_compare_and_pass(plan, tmp_path):
    """the routed database names the one-bit tap bus clk_c0[0] where the generator declares clk_c0 (live: fclk_in_cland_dn_0[0])"""
    f = db_sdc(plan, tmp_path, edit=lambda t: t.replace("[get_ports clk_c0]", "[get_ports {clk_c0[0]}]"))
    rc, rep, out = run(plan, tmp_path / "out", f)
    assert rc == 0 and rep["db_sdc"]["one_bit_bus_aliases"] == {"clk_c0[0]": "clk_c0"} and rep["db_sdc"]["n_compared"] == 4


def test_recognised_bus_bit_form_still_compares_values(plan, tmp_path):
    f = db_sdc(plan, tmp_path, edit=lambda t: t.replace("-147.5000 [get_ports clk_c0]", "-147.6000 [get_ports {clk_c0[0]}]"))
    rc, rep, out = run(plan, tmp_path / "out", f)
    assert rc == 4 and "port:clk_c0.early" in rep["db_sdc"]["latency_diff"]


def test_multi_bit_bus_is_not_aliased_and_is_missing(plan, tmp_path):
    extra = "set_clock_latency -source -clock clk -147.5000 [get_ports {clk_c0[1]}]\n"
    f = db_sdc(plan, tmp_path, edit=lambda t: t.replace("[get_ports clk_c0]", "[get_ports {clk_c0[0]}]"), extra=extra)
    rc, rep, out = run(plan, tmp_path / "out", f)
    assert rc == 7 and "REGEN MISSING: port:clk_c0[1]" in out and "REGEN MISSING: port:clk_c0.early in the regenerated SDC" in out


def test_reverse_clock_port_check_reports_generated_ports_the_database_lacks(plan, tmp_path):
    f = db_sdc(plan, tmp_path, edit=lambda t: t.replace(" clk_t5 ", " "))
    rc, rep, out = run(plan, tmp_path / "out", f)
    assert rc == 7 and rep["db_sdc"]["clk_ports_generated_not_in_db"] == ["clk_t5"]
    assert "REGEN MISSING: clock port clk_t5 in the regenerated create_clock list" in out and rep["db_sdc"]["n_latency_diff"] == 0


def test_missing_is_a_different_class_from_a_value_mismatch(plan, tmp_path):
    f = db_sdc(plan, tmp_path, ck_extra=["clk_c1"], edit=lambda t: t.replace("-147.5000 [get_ports clk_c0]", "-100.0000 [get_ports clk_c0]"))
    rc, rep, out = run(plan, tmp_path / "out", f)
    assert rc == 4 and "REGEN MISMATCH" in out and "REGEN MISSING" in out       # a value mismatch outranks missing, both are reported
    only = db_sdc(plan, tmp_path, ck_extra=["clk_c1"])
    assert run(plan, tmp_path / "out2", only)[0] == 7


def test_single_latency_database_against_a_generated_window_is_reported_as_window(plan, tmp_path, monkeypatch):
    """CLOSURE-QC-STAGE: cl1e5219ea / cl086d85ba database SDCs hold ONE latency per lane-core tap, the live generator a 25-60 ps window"""
    real = G.core_tap_ff_sdc
    line = "set_clock_latency -source -early -clock clk -172.5000 [get_ports clk_c0]\n"
    monkeypatch.setattr(G, "core_tap_ff_sdc", lambda P, tn: real(P, tn) + line)
    f = db_sdc(plan, tmp_path, edit=lambda t: t.replace(line, ""))
    rc, rep, out = run(plan, tmp_path / "out", f)
    assert rc == 4 and rep["db_sdc"]["n_window_vs_single"] == 1 and "port:clk_c0.early" in rep["db_sdc"]["window_vs_single"]
    assert "(WINDOW: database holds a single latency)" in out


# ---- re-review f40632e: the one-bit alias must never mask, only index 0 of a one-bit bus, unreadable create_clock => rc 5 ----
COLL = "set_clock_latency -source -early -clock clk 999.0000 [get_ports {clk_c0[0]}]\n"


@pytest.mark.parametrize("before", [True, False])
def test_database_with_both_scalar_and_bit0_is_reported_in_either_order(plan, tmp_path, before):
    """a database holding clk_c0 AND clk_c0[0] (the extra 999 ps line) must never exit 0: the order of the two statements is irrelevant"""
    P, tt, ff = gen_texts(plan)
    scalar = "set_clock_latency -source -clock clk -147.5000 [get_ports clk_c0]\n"
    f = db_sdc(plan, tmp_path, edit=(lambda t: t.replace(scalar, COLL + scalar)) if before else (lambda t: t.replace(scalar, scalar + COLL)))
    rc, rep, out = run(plan, tmp_path / "out", f)
    assert rc == 7 and "REGEN MISSING: port:clk_c0[0].early in the database SDC" in out and "REGEN PASS" not in out
    assert rep["db_sdc"]["one_bit_bus_aliases"] == {} and rep["db_sdc"]["n_latency_diff"] == 0


def test_alias_function_collision_and_guards():
    f = R.one_bit_aliases
    assert f({"a[0]"}, {"a"}) == {"a[0]": "a"}
    assert f({"a[0]", "a"}, {"a"}) == {}                      # the database holds the scalar too: no rename
    assert f({"a[0]", "a[1]"}, {"a"}) == {}                   # not a one-bit bus
    assert f({"a[0]"}, {"a", "a[1]"}) == {}                   # the generator declares NAME[..] itself
    assert f({"a[0]"}, {"a[0]"}) == {}                        # nothing to rename: the generator has no scalar
    assert f({"a[3]"}, {"a"}) == {}                           # only index 0, never a lone bit 3
    assert f({"a[12]"}, {"a"}) == {} and f({"a[10]"}, {"a"}) == {}


def test_a_lone_bit_3_database_port_is_not_the_scalar_and_is_missing(plan, tmp_path):
    f = db_sdc(plan, tmp_path, edit=lambda t: t.replace("[get_ports clk_c0]", "[get_ports {clk_c0[3]}]"))
    rc, rep, out = run(plan, tmp_path / "out", f)
    assert rc == 7 and rep["db_sdc"]["one_bit_bus_aliases"] == {} and "REGEN MISSING: port:clk_c0[3].early in the database SDC" in out


def test_generator_declaring_bits_blocks_the_alias_in_the_comparison():
    v = lambda *n: {("port", x): {"early": 1.0, "late": 1.0} for x in n}      # noqa: E731
    c = R.compare_latency(v("a[0]"), v("a", "a[1]"), {})
    assert c["aliases"] == {} and "port:a[0].early" in c["missing_in_generated"] and "port:a.early" in c["missing_in_database"]
    c = R.compare_latency(v("a[0]"), v("a"), {})
    assert c["aliases"] == {"a[0]": "a"} and not c["value_diff"] and not c["missing_in_generated"] and not c["missing_in_database"]


def test_clock_list_collision_is_not_aliased(plan, tmp_path):
    f = db_sdc(plan, tmp_path, ck_extra=["clk_c0[0]"])
    rc, rep, out = run(plan, tmp_path / "out", f)
    assert rc == 7 and rep["db_sdc"]["clk_ports_db_not_in_ctx"] == ["clk_c0[0]"]


def test_partly_unreadable_create_clock_list_is_unparsed_exit_5(plan, tmp_path):
    """one readable statement + one whose port list cannot be read: must not shrink to the readable part (continue) but fail closed"""
    f = db_sdc(plan, tmp_path, edit=lambda t: t + "create_clock -name clk -period 833.0 -add [get_ports $extra]\n")
    rc, rep, out = run(plan, tmp_path / "out", f)
    assert rc == 5 and "no create_clock -name clk port list" in out and "REGEN PASS" not in out
    assert R.parse_clk_ports("create_clock -name clk -period 1 [get_ports {a}]\ncreate_clock -name clk -period 1 -add [get_ports $x]\n") is None


@pytest.mark.parametrize("line", [
    "set_clock_latency -source -early -early -clock clk -3.0000 [get_ports a]",                        # duplicate flag
    "set_clock_latency -source -late -late -clock clk -3.0000 [get_ports a]",
    "set_clock_latency -source -source -early -clock clk -3.0000 [get_ports a]",                       # duplicate -source
    "set_clock_latency -source -early -clock [get_clocks {a}] -clock [get_clocks {b}] -3.0000 [get_ports a]",    # two -clock selectors
    "set_clock_latency -source -early -clock [get_clocks {a*}] -3.0000 [get_ports a]",                  # unreadable -clock selector
    "set_clock_latency -source -early -clock clk -3.0000 [get_ports {a}",                               # no closing bracket
    "set_clock_latency -source -early -clock clk -3.0000 [get_ports {a}] [get_ports {b}]"])             # two main selectors
def test_more_unreadable_statements_stay_unparsed(line):
    r = R.parse_latency(line + "\n")
    assert r.n_source == 1 and r.n_parsed == 0 and r.unparsed == [line]


def test_alias_needs_the_generator_scalar():
    assert R.one_bit_aliases({"a[0]"}, {"b"}) == {}


def test_create_clock_statement_without_ports_is_unparsed_exit_5(plan, tmp_path):
    f = db_sdc(plan, tmp_path, edit=lambda t: t.replace(t.splitlines()[0], "create_clock -name clk -period 833.0"))
    rc, rep, out = run(plan, tmp_path / "out", f)
    assert rc == 5 and "no create_clock -name clk port list" in out
