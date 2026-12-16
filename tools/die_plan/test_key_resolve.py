"""KEY-RESOLVE: the two measured cases (S81 col_h10_r1 u_u_y_xb_5_0.u, KV kv3_hg relay inside the q0 hard macro), the name forms the
place hook accepts (never dropped), unique rename, report-only taps, and the kit_gen_lint seat_miss flow."""
import json

import key_resolve as KR
import seat_match as SM


def _mod(cells=None, nets=None, top=False, box=False):
    attrs = {}
    if top:
        attrs["top"] = "1"
    if box:
        attrs["blackbox"] = "1"
    return {"attributes": attrs, "cells": {n: {"type": t} for n, t in (cells or {}).items()},
            "netnames": {n: {"bits": list(range(w))} for n, w in (nets or {}).items()}}


DESIGN = {"modules": {
    "kit": _mod({"u_bound": "bound"}, top=True),
    "bound": _mod({"u_u_y_xb_5_0": "rly", "u_q0": "qkd_ectlk_q0", "u_pad": "ot_s81_rck", "u_u_lf0_u_crr_rxsb": "leaf",
                   "u_u_x_2_2": "stn", "u_sync": "ASYNC_BB"}, {"d_q": 4, "u_y_xd_a_0_1": 1}),
    "rly": _mod(nets={"r": 8, "rsi": 1}),
    "leaf": _mod(nets={"q": 2}),
    "stn": _mod(nets={"g_seg[0].run": 1, "plain": 1}),
    "qkd_ectlk_q0": _mod(nets={"ck": 4}, box=True),
    "ASYNC_BB": _mod(box=True),
    "ot_s81_rck": _mod(nets={"q": 1}),
}}
KV_KEY = "u_q0.u_rst_pin_relay_rst_n[0].g_r.r[0]"
S81_KEY = "u_u_y_xb_5_0.u"


def design():
    return KR.Design(DESIGN, {"qkd_ectlk_q0"})


def test_measured_cases_are_absent():
    d = design()
    assert d.resolve(S81_KEY) == ("ABSENT", None)
    assert d.resolve(KV_KEY) == ("ABSENT", None)


def test_forms_the_place_hook_seats_are_ok():
    d = design()
    for k in ("u_u_y_xb_5_0.r[3]", "u_bound.u_u_y_xb_5_0.r[7]", "u_u_y_xb_5_0/r[0]", "u_u_y_xb_5_0", "d_q[2]", "d_q",
              "u_u_crr_rxsb/q[1]", "u_u_x_2_2.run", "u_u_x_2_2.g_seg[0].run", "u_u_y_xb_5_0.r[1]__rs0", "u_u_y_xb_5_0.q[3]"):
        assert d.resolve(k)[0] == "OK", k


def test_unique_rename_and_black_box():
    d = design()
    assert d.resolve("u_y_xd_a_k0_1") == ("RENAMED", "u_y_xd_a_0_1")
    assert d.resolve("u_sync.inner.q")[0] == "UNJUDGED"          # black box that is no hard macro of the kit


def _kit(tmp_path, extra=""):
    kit = tmp_path / "kit"
    (kit / "rtl").mkdir(parents=True)
    (kit / "macros").mkdir()
    (kit / "macros" / "qkd_ectlk_q0.lef").write_text("")
    (kit / "elab.json").write_text(json.dumps(DESIGN))
    (kit / "istations.tcl").write_text(
        "rs_place_all [dict create {u_u_y_xb_5_0.r[0]} {1 2} {" + S81_KEY + "} {3 4} {" + KV_KEY + "} {5 6} {u_y_xd_a_k0_1} {7 8}]\n"
        "rs_rank_line {u_gone.r[0] u_gone.q} 1 2 3 4 asc\nrs_rank_line {u_u_y_xb_5_0.r[4] u_u_y_xb_5_0.q} 1 2 3 4 asc\n" + extra)
    (kit / "core_taps.txt").write_text("# port inst pin\nclk_c0 u_bound.u_gone_core clk 1 2\nclk_c1 u_bound.u_q0 ck[0] 1 2\n")
    return kit


def test_apply_drops_remaps_reports_and_is_loud(tmp_path):
    kit = _kit(tmp_path)
    rec = KR.run(kit, kit / "elab.json", apply=True)
    assert sorted(rec["dropped"]) == sorted([S81_KEY, KV_KEY]) and rec["renamed"] == {"u_y_xd_a_k0_1": "u_y_xd_a_0_1"}
    t = (kit / "istations.tcl").read_text()
    assert S81_KEY not in t and KV_KEY not in t and "{u_y_xd_a_0_1} {7 8}" in t and "{u_u_y_xb_5_0.r[0]} {1 2}" in t
    assert "# KEY-RESOLVE dropped" in t and t.count("\nrs_rank_line ") == 1
    assert t.splitlines()[0].count("{") == t.splitlines()[0].count("}")
    assert [(o["kind"], o["key"]) for o in rec["other"]] == [("tap", "u_bound.u_gone_core")]
    assert "u_gone_core" in (kit / "core_taps.txt").read_text()          # taps are report-only
    assert any(x.startswith("KEY-RESOLVE DROPPED 3") for x in KR.lines(rec))
    assert json.loads((kit / "key_resolve.json").read_text())["applied"] == ["istations.tcl"]
    again = KR.run(kit, kit / "elab.json", apply=True)                   # a second pass keeps the first record
    assert again["dropped"] == rec["dropped"]


def test_clean_kit_is_silent_and_untouched(tmp_path):
    kit = _kit(tmp_path)
    (kit / "core_taps.txt").unlink()
    text = "rs_place_all [dict create {u_u_y_xb_5_0.r[0]} {1 2} {d_q[1]} {3 4}]\n"
    (kit / "istations.tcl").write_text(text)
    rec = KR.run(kit, kit / "elab.json", apply=True)
    assert KR.lines(rec) == [] and (kit / "istations.tcl").read_text() == text


def test_all_absent_leaves_the_kit(tmp_path):
    kit = _kit(tmp_path)
    (kit / "core_taps.txt").unlink()
    text = "rs_place_all [dict create {u_no1.r} {1 2} {u_no2.r} {3 4}]\n"
    (kit / "istations.tcl").write_text(text)
    rec = KR.run(kit, kit / "elab.json", apply=True)
    assert (kit / "istations.tcl").read_text() == text and rec["note"].startswith("every seat")


def test_verified_unknown_keys_pass_seat_miss(monkeypatch):
    monkeypatch.setattr(SM, "kit_scan", lambda kit: {"n": 1, "keys": {"a.b": "UNKNOWN"}, "dead": {}, "conflict": {}, "hint": {}})
    assert SM.kit_lines("k") and SM.kit_lines("k", verified={"a.b"}) == []


def test_lint_tcl_writes_the_hierarchy():
    import kit_gen_lint as KGL
    assert "yosys write_json /work/gen_lint_hier.json" in KGL.lint_tcl({"DESIGN_NAME": ["t"]})


def test_kit_recorded_opt_in_applies_without_the_env(tmp_path):
    kit = _kit(tmp_path)
    assert not KR.run(kit, kit / "elab.json", apply=False)["applied"]
    (kit / "kit_effective_env.json").write_text(json.dumps({"OT_KEY_RESOLVE": "1"}))
    assert KR.run(kit, kit / "elab.json", apply=False)["applied"] == ["istations.tcl"]


def test_gen_records_the_opt_in(monkeypatch):
    import gen_phys as GP
    monkeypatch.setenv("OT_KEY_RESOLVE", "1")
    assert GP.kit_effective_env()["OT_KEY_RESOLVE"] == "1"
    monkeypatch.delenv("OT_KEY_RESOLVE")
    assert "OT_KEY_RESOLVE" not in GP.kit_effective_env()


def _strip_wrappers_old(wrappers, names):
    """the pre-1216 loop, kept here as the reference for strip_wrappers"""
    out = set(names)
    for w in wrappers:
        pre = w + "."
        for s in list(out):
            if s.startswith(pre):
                out.add(s[len(pre):])
    return out


def test_strip_wrappers_matches_the_old_loop():
    import random
    rng = random.Random(1216)
    parts = ["a", "b", "c", "u_x", "u_y[0]", "g", ""]
    wrapper_pool = ["a", "b", "c", "u_x", "u_y[0]", "a.b", "b.a", "a.b.c", "", ".a"]   # dotted: a partly flattened top
    for _ in range(600):
        names = {".".join(rng.choice(parts) for _ in range(rng.randint(1, 5))) for _ in range(rng.randint(0, 40))}
        wrappers = rng.sample(wrapper_pool, rng.randint(0, len(wrapper_pool)))
        assert KR.strip_wrappers(wrappers, names) == _strip_wrappers_old(wrappers, names), (wrappers, names)


def test_strip_wrappers_order_and_chains():
    # b runs after a: a name a gives up that starts with "b." is stripped again; one that starts with "a." is not
    assert KR.strip_wrappers(["a", "b"], {"a.b.x", "a.a.y"}) == {"a.b.x", "b.x", "x", "a.a.y", "a.y"}
    # b ran before a: what a gives up is not stripped by b
    assert KR.strip_wrappers(["b", "a"], {"a.b.x"}) == {"a.b.x", "b.x"}
    # a wrapper whose name holds a dot (partly flattened top)
    assert KR.strip_wrappers(["u_a.u_b"], {"u_a.u_b.r_q", "u_a.u_c"}) == {"u_a.u_b.r_q", "r_q", "u_a.u_c"}


def test_flat_top_is_linear():
    import time
    n = 20000
    mods = {"top": _mod({f"u_c{i}": "leaf" for i in range(n)}, top=True), "leaf": _mod(nets={"q": 2})}
    t = time.time()
    exact = KR.Design({"modules": mods}).names()[0]
    assert time.time() - t < 60           # about 1 s linear; the old loop made about 1.2e9 prefix tests here (many minutes)
    assert {"u_c7.q", "q", "q[]", "u_c7"} <= exact
