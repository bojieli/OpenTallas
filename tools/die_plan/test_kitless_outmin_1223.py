"""OUTMIN 12-23 (TOOLFIX, COORD; blocks hd_host_n e028b95da2a8): a record whose applied out_min is positive (contract + tap window, split unknown) no longer
refuses the sdc_lint.json: kitless writes the APPLIED values (hold_out_min_applied_ps), seam = -in_min, source 'record overlay, out_min split unknown',
and sdc_lint checks every output's min delay against the applied value.  No overlay line = no such context; a --plan that contradicts in_min refuses.
Also: kitless imports ring_tags from its own directory under python3 -I; a post-route SDC the tags cannot be read from refuses (RingTagsError)."""
import json


def ports_of(d):
    c = json.loads(d.read_text())
    return {k: c.get(k, []) for k in ("clock_ports", "inputs", "outputs")}

import re
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import kitless as K  # noqa: E402
import sdc_lint  # noqa: E402
from test_kitless_seam_1223 import plan_file, rec, tiny_kit  # noqa: E402
from test_sdc_lint import _errs  # noqa: E402


def with_out(txt, v):
    """the kit SDC with every min output delay set to v"""
    out = re.sub(r"(set_output_delay\s+)(-?[\d.]+)(\s[^\n]*-min)", lambda m: m.group(1) + "%.4f" % v + m.group(3), txt)
    out = re.sub(r"(set_output_delay[^\n]*-min\s+)(-?[\d.]+)", lambda m: m.group(1) + "%.4f" % v, out)
    return out


def test_a_positive_applied_out_min_is_written_as_applied():
    c = K.synth_sdc_lint(rec(-90.0, 50.0))
    assert (c["hold_in_min_ps"], c["hold_out_min_applied_ps"], c["hold_out_min_ps"], c["seam_hold_ps"]) == (-90.0, 50.0, 0.0, 90.0)
    assert "out_min split unknown" in c["seam_hold_source"] and "NOT cross-checked" in c["seam_hold_source"]
    assert K.synth_sdc_lint(rec(-110.0, 10.0))["seam_hold_ps"] == 110.0                        # follows the record's in_min, not a constant
    assert "hold_out_min_applied_ps" not in K.synth_sdc_lint(rec(-40.0, 0.0))                  # out_min 0 stays the plain contract


def test_plan_in_min_equal_is_named_and_different_refuses(tmp_path):
    sh = {"seam_hold": {"sender_ps": 0.0, "seam_ps": 90.0}}
    c = K.synth_sdc_lint(rec(-90.0, 50.0), plan=plan_file(tmp_path, sh), unit="u")
    assert "in_min equal to the plan's" in c["seam_hold_source"]
    with pytest.raises(K.KitlessError, match="declares in_min"):
        K.synth_sdc_lint(rec(-40.0, 50.0), plan=plan_file(tmp_path, sh), unit="u")


def test_the_lint_checks_the_constraint_against_the_applied_value():
    txt, ctx = tiny_kit()
    c = K.synth_sdc_lint(rec(-40.0, 50.0))
    kit = dict(ctx, hold_in_min_ps=c["hold_in_min_ps"], hold_out_min_ps=c["hold_out_min_ps"], hold_out_min_applied_ps=50.0, seam_hold_ps=c["seam_hold_ps"])
    at50 = with_out(txt, 50.0)
    assert at50 != txt and not [e for e in _errs(at50, kit) if "min output delay" in e]               # out_min 50 accepted, checked at 50
    assert any("applied 50" in e for e in _errs(with_out(txt, 0.0), kit))                           # a constraint with out_min 0 is red
    assert any("applied 50" in e for e in _errs(with_out(txt, 60.0), kit))                          # and one above it
    assert not any("applied" in e for e in _errs(at50, dict(kit, hold_out_min_applied_ps=None)))   # without the key the old legacy check applies instead


def test_without_an_overlay_line_no_applied_context_exists_and_a_50_constraint_is_red():
    r = rec(-40.0, 50.0)
    for c in ("tt", "ff"):
        r["corners"][c]["overlay"] = "legacy"
    c = K.synth_sdc_lint(r)
    assert "hold_out_min_applied_ps" not in c and "hold_in_min_ps" not in c
    txt, ctx = tiny_kit()
    assert any("min output delay" in e for e in _errs(with_out(txt, 50.0), ctx))


def test_check_lint_keeps_hold_compares_the_applied_value():
    c = K.synth_sdc_lint(rec(-90.0, 50.0))
    K.check_lint_keeps_hold(rec(-90.0, 50.0), c)
    with pytest.raises(K.KitlessError):
        K.check_lint_keeps_hold(rec(-90.0, 50.0), dict(c, hold_out_min_applied_ps=40.0))


# ---- python3 -I and RingTagsError -----------------------------------------------------------------------------------------------------
LOAD = ("import importlib.util, sys\n"
        "spec = importlib.util.spec_from_file_location('kitless_iso', sys.argv[1]); K = importlib.util.module_from_spec(spec); spec.loader.exec_module(K)\n")


def run_iso(body, *args):
    return subprocess.run([sys.executable, "-I", "-B", "-c", LOAD + body, str(HERE / "kitless.py"), *args], capture_output=True, text=True, cwd="/")


def test_ring_tags_import_works_under_isolated_mode():
    sdc = "create_clock -name fclk_in_a -period 833 [get_ports {fclk_in_a[0]}]\nset_input_delay 1.0 -clock [get_clocks {fclk_in_a}] -max -add_delay [get_ports {a[0]}]\n"
    r = run_iso("print(K.derive_ring_tags(sys.argv[2], 'x'))", sdc)
    assert r.returncode == 0 and "OT_FWD_RING_INPUTS" in r.stdout, r.stderr


def test_a_post_route_sdc_the_tags_cannot_be_read_from_refuses():
    bad = "create_clock -name fclk_in_a -period 833 [get_ports {fclk_in_a[0]}]\nset_input_delay 1.0 -clock [get_clocks {fclk_in_a}] -max \\\n  -add_delay [get_ports {a[0]}]\n"
    with pytest.raises(K.KitlessError, match="cannot be derived"):
        K.derive_ring_tags(bad, "6_final.sdc")
    r = run_iso("\ntry:\n    K.derive_ring_tags(sys.argv[2], 'x')\nexcept K.KitlessError as e:\n    print('REFUSED', e)\n", bad)
    assert "REFUSED" in r.stdout, r.stderr


# ---- plan kit_context (HEAD-REBUILD hd_host_n: --plan only cross-checked the seam, nine plan checks stayed skipped) ----------------------------------
def tiny_plan(tmp_path):
    from test_sdc_lint import TINY
    p = tmp_path / "tiny.json"
    p.write_text(json.dumps(TINY))
    return p


def tiny_type():
    import schema
    from test_sdc_lint import TINY
    P = schema.Plan(TINY)
    return next(t for t in P.types if not P.types[t].get("hard") and any(p["type"] == t for p in P.parts.values()))


def test_with_a_plan_the_plan_row_checks_are_in_the_context_and_say_so(tmp_path):
    tn = tiny_type()
    _, full = tiny_kit()
    c = K.synth_sdc_lint(rec(-40.0, 0.0), plan=tiny_plan(tmp_path), unit=tn)
    assert c["kit_context_source"].startswith("die plan") and tn in c["kit_context_source"]
    assert c["io_floor_ps"] == full["io_floor_ps"] and c["port_latency_ps"] == full["port_latency_ps"] and c["port_period_mult"] == full["port_period_mult"]
    assert c["seam_hold_ps"] == 40.0 and c["hold_out_min_ps"] == 0.0                         # the record's hold keys are not overwritten by the plan's
    assert "kit_context_source" not in K.synth_sdc_lint(rec(-40.0, 0.0))                       # without a plan: skipped checks, no claim


def test_a_clock_only_plan_gives_no_context_and_a_plan_without_the_unit_refuses(tmp_path):
    assert "io_floor_ps" not in K.synth_sdc_lint(rec(), plan=plan_file(tmp_path, {"insertion_tol_ps": 40.0}), unit="lep")
    with pytest.raises(K.KitlessError, match="no type"):
        K.synth_sdc_lint(rec(-40.0, 0.0), plan=tiny_plan(tmp_path), unit="nope")


def test_the_lint_with_the_plan_context_checks_what_it_skipped():
    txt, full = tiny_kit()
    c = K.synth_sdc_lint(rec(-40.0, 0.0))
    ctx = dict(full, hold_in_min_ps=c["hold_in_min_ps"], hold_out_min_ps=c["hold_out_min_ps"], seam_hold_ps=c["seam_hold_ps"])
    assert _errs(txt, ctx) == []
    floor = next(iter(full["io_floor_ps"]), None)
    if floor is not None:
        bad = dict(ctx, io_floor_ps={floor: full["io_floor_ps"][floor] + 100000.0})
        assert any("relaxation" in e for e in _errs(txt, bad))                         # the IO budget check is armed by the context key


# ---- PR-REVIEW / COORD on #919 -------------------------------------------------------------------------------------------------------------
def test_the_signoff_session_times_with_the_applied_out_min():
    import signoff
    c = K.synth_sdc_lint(rec(-90.0, 50.0))
    t = signoff.session_tcl("tt", [], True, hold_in_min=c["hold_in_min_ps"], hold_out_min=c["hold_out_min_ps"], hold_out_applied=c["hold_out_min_applied_ps"])
    assert "out_min 50" in t and "out_min 0" not in t
    t2 = signoff.session_tcl("tt", [], True, hold_in_min=-90.0, hold_out_min=0.0, tap_window=50.0)          # the window of a plan context is NOT added twice
    assert "out_min 50" in t2
    t3 = signoff.session_tcl("tt", [], True, hold_in_min=-90.0, hold_out_min=0.0, tap_window=50.0, hold_out_applied=50.0)
    assert "out_min 50" in t3 and "out_min 100" not in t3
    with pytest.raises(ValueError):
        signoff.session_tcl("tt", [], True, hold_in_min=-90.0, hold_out_min=10.0)                           # the old waiver guard stays for a plain context


def test_the_session_reads_the_applied_key_from_the_context_file():
    import inspect
    import signoff
    assert 'hold_out_applied=lctx.get("hold_out_min_applied_ps")' in inspect.getsource(signoff).replace("\n", " ").replace("  ", " ") or \
        "hold_out_min_applied_ps" in inspect.getsource(signoff.run_signoff if hasattr(signoff, "run_signoff") else signoff)


def test_a_plan_with_sender_20_and_seam_110_is_a_reported_difference(tmp_path):
    sh = {"seam_hold": {"sender_ps": 20.0, "seam_ps": 110.0}}
    c = K.synth_sdc_lint(rec(-90.0, 50.0), plan=plan_file(tmp_path, sh), unit="u")
    assert c["seam_hold_ps"] == 110.0 and c["hold_out_min_ps"] == -20.0 and c["hold_out_min_applied_ps"] == 50.0
    assert "DIFFERENCE" in c["seam_hold_source"] and "110" in c["seam_hold_source"] and "90" in c["seam_hold_source"]
    ok = K.synth_sdc_lint(rec(-90.0, 50.0), plan=plan_file(tmp_path, {"seam_hold": {"sender_ps": 0.0, "seam_ps": 90.0}}), unit="u")
    assert "DIFFERENCE" not in ok["seam_hold_source"]
    with pytest.raises(K.KitlessError, match="declares in_min"):                       # plan seam below -in_min: its in_min differs from the record's
        K.synth_sdc_lint(rec(-90.0, 50.0), plan=plan_file(tmp_path, {"seam_hold": {"sender_ps": 0.0, "seam_ps": 60.0}}), unit="u")


def test_the_signoff_lint_line_names_the_sources_and_the_absent_fields(tmp_path):
    import signoff
    c = K.synth_sdc_lint(rec(-90.0, 50.0))
    assert c["kit_context_absent"] and "io_floor_ps" in c["kit_context_absent"] and "tap_window_ps" in c["kit_context_absent"]
    txt, _ = tiny_kit()
    d = tmp_path / "ctx.json"
    d.write_text(json.dumps(dict(c)))
    s = tmp_path / "c.sdc"
    s.write_text(txt)
    res = signoff.run_sdc_lint(dict(sdc=str(s), sdc_lint_ctx=str(d), sdc_source="t"), ports_of(d))
    assert "out_min split unknown" in res["mode"] and "plan-context keys absent" in res["mode"] and "io_floor_ps" in res["mode"]



def test_a_missing_prep_asset_is_named_in_the_refusal(tmp_path, monkeypatch):
    def boom(P, tn):
        raise FileNotFoundError(2, "No such file or directory", "/rt/prep/NF6/assets/sink_bins_8.json")
    monkeypatch.setattr(sdc_lint, "kit_context", boom)
    with pytest.raises(K.KitlessError, match="sink_bins_8.json"):
        K.synth_sdc_lint(rec(-40.0, 0.0), plan=tiny_plan(tmp_path), unit=tiny_type())


def test_every_plan_key_not_owned_by_the_record_is_taken(tmp_path, monkeypatch):
    _, full = tiny_kit()
    fake = dict(full, tap_window_in_ps={"a": 1.0}, tap_offset_ps={"p": (1, 2)}, edge_clock_cdc=[1], mcp_lines=["x"], root_async_reset=True, hard_clock_sources=["h"],
                io_floor_ps={"a": 1.0}, ring_clock_ports=["r"], straps=["s"], tap_window_ps=30.0, hold_out_min_ps=-20.0, seam_hold_ps=110.0, hold_in_min_ps=-90.0)
    monkeypatch.setattr(sdc_lint, "kit_context", lambda P, tn: fake)
    c = K.synth_sdc_lint(rec(-40.0, 50.0), plan=tiny_plan(tmp_path), unit=tiny_type())
    for k in ("tap_window_in_ps", "tap_offset_ps", "edge_clock_cdc", "mcp_lines", "root_async_reset", "hard_clock_sources", "io_floor_ps", "ring_clock_ports", "straps", "tap_window_ps"):
        assert c[k] == fake[k], k
    assert c["hold_in_min_ps"] == -40.0 and c["seam_hold_ps"] == 40.0 and "_plan_hold" not in c        # record-owned keys stay the record's
    assert "DIFFERENCE" in c["kit_context_source"] and "seam_hold_ps 110 vs derived 40" in c["kit_context_source"]      # plan vs derived reported
    assert "plan hold_out_min_ps -20 vs derived 0" in c["kit_context_source"]
    assert "hold_out_min_ps" in c["kit_context_not_copied"] and "seam_hold_ps" in c["kit_context_not_copied"] and "tap_window_in_ps" not in c["kit_context_not_copied"]
    assert "tap_window_ps 30.0 vs applied out_min minus contract out_min 50" in c["kit_context_source"]


def test_the_nine_keys_are_in_the_context_and_dropping_one_is_visible(tmp_path):
    tn = tiny_type()
    _, full = tiny_kit()
    c = K.synth_sdc_lint(rec(-40.0, 0.0), plan=tiny_plan(tmp_path), unit=tn)
    for k in K.PLAN_CONTEXT_KEYS:
        if k in full:
            assert k in c and c[k] == full[k], k
    assert "io_floor_ps" in c and "port_latency_ps" in c and "port_period_mult" in c


def test_the_mode_line_carries_every_source_key(tmp_path):
    import signoff
    txt, _ = tiny_kit()
    d = tmp_path / "ctx.json"
    d.write_text(json.dumps(dict(K.synth_sdc_lint(rec(-90.0, 50.0)), kit_context_source="KCS-X", fwd_ring_source="FRS-X")))
    s = tmp_path / "c.sdc"
    s.write_text(txt)
    mode = signoff.run_sdc_lint(dict(sdc=str(s), sdc_lint_ctx=str(d), sdc_source="t"), ports_of(d))["mode"]
    assert "NOT copied" not in mode
    d.write_text(json.dumps(dict(json.loads(d.read_text()), kit_context_not_copied=["seam_hold_ps"])))
    assert "NOT copied (the record's value is used): seam_hold_ps" in signoff.run_sdc_lint(dict(sdc=str(s), sdc_lint_ctx=str(d), sdc_source="t"), ports_of(d))["mode"]
    assert "KCS-X" in mode and "FRS-X" in mode and "seam_hold_source" in mode and "hold_out_min_source" in mode
