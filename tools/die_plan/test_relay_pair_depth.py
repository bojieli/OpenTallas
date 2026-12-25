"""PAIR-DEPTH 12-25: one added depth per core pair (relay_depth.py), the check that sees ports without a row (bundle_depth_check.py)
and the detailed-route gate (relay_scan_gate.py).  Red control: S81 gunit__t1 as it was planned, routed and counted."""
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import bundle_depth_check as B  # noqa: E402
import core_conns_from_bind as CC  # noqa: E402
import relay_depth as RD  # noqa: E402
import relay_scan_gate as G  # noqa: E402

# (source core, source port, sink core, sink port, width, wire um): the L0 -> L4, L5 -> L4 and L4 -> L5 links of gunit__t1
LINKS = [("l0", "g_v", "l4", "g_v", 1, 375), ("l0", "g_i", "l4", "g_i", 4, 375), ("l0", "g_acc", "l4", "g_acc", 5, 508),
         ("l0", "g_d", "l4", "g_d", 320, 512), ("l0", "j_v", "l4", "j_v", 1, 380), ("l5", "ct_v", "l4", "hct5_v", 1, 153),
         ("l5", "ct_b", "l4", "hct5_b", 170, 489), ("l4", "cwo_v", "l5", "cw_v", 1, 450), ("l4", "cwo_a", "l5", "cw_a", 8, 365),
         ("l4", "cwo_d", "l5", "cw_d", 256, 427), ("l4", "rn_o", "l5", "rs_i", 276, 300), ("l4", "launch", "l5", "launch", 1, 300)]
ROWS = [("l4", "g_acc", 5), ("l4", "g_d", 320), ("l4", "hct5_b", 170), ("l5", "cw_d", 256), ("l5", "cw_v", 1)]      # the plan's rows
FIX = [("l4", "g_v", 1), ("l4", "g_i", 4), ("l4", "hct5_v", 1), ("l5", "cw_a", 8)]


def row(core, port, w, D=1):
    return dict(inst=f"u_gunit_u_{core}", port=port, side="sink", bits=[0, w - 1], D=D)


@pytest.fixture
def gunit(tmp_path):
    """(plan, bound text) with real LEF files, so the unpatched trace runs"""
    pins = {c: {} for c in ("l0", "l4", "l5")}
    for s, sp, k, kp, w, _um in LINKS:
        pins[s][sp] = ("OUTPUT", w)
        pins[k][kp] = ("INPUT", w)
    hcs = []
    for c, ps in pins.items():
        lef = [f"MACRO dsdv_gunit_{c}"]
        for p, (d, w) in ps.items():
            for i in range(w):
                nm = p if w == 1 else f"{p}[{i}]"
                lef += [f"  PIN {nm}", f"    DIRECTION {d} ;", f"  END {nm}"]
        (tmp_path / f"{c}.lef").write_text("\n".join(lef + [f"END dsdv_gunit_{c}", ""]))
        hcs.append(dict(inst=f"u_gunit.u_{c}", module=f"dsdv_gunit_{c}", lef=str(tmp_path / f"{c}.lef"), pins=1, origin_um=[0.0, 0.0],
                        outline_um=[40.0, 40.0]))
    conn = {c: [] for c in pins}
    wires = []
    for s, sp, k, kp, w, _um in LINKS:
        n = f"w_{s}_{sp}"
        wires.append(f"    wire {f'[{w - 1}:0] ' if w > 1 else ''}{n};")
        conn[s].append(f".{sp}({n})")
        conn[k].append(f".{kp}({n})")
    text = "module s81p_gunit__t1 (input wire clk);\n" + "\n".join(wires) + "\n" + "\n".join(
        f"    dsdv_gunit_{c} u_u_gunit_u_{c} ({', '.join(v)});" for c, v in conn.items()) + "\nendmodule\n"
    plan = {"partition_types": {"gunit__t1": {"module": "s81p_gunit__t1", "outline_um": [1200.0, 1200.0], "hard_cores": hcs,
                                              "relay_depth": [row(*r) for r in ROWS]}}}
    return plan, text


def generate(gunit, monkeypatch, **kw):
    plan, text = gunit
    tab = {}
    for s, sp, k, kp, w, um in LINKS:
        tab.setdefault(s, {})[sp] = {str(i): (0.0, 0.0) for i in range(w)}
        tab.setdefault(k, {})[kp] = {str(i): (float(um), 0.0) for i in range(w)}
    monkeypatch.setattr(RD, "_pin_table", lambda hc, plan_dir: tab[hc["inst"][-2:]])
    rows, rep = RD.type_rows(plan, "gunit__t1", text, limit=405.0, **kw)
    return {(r["inst"][-2:], r["port"]): r["D"] for r in rows}, rep


def test_generator_red_control_is_the_gunit_fault(gunit, monkeypatch):
    got, _ = generate(gunit, monkeypatch, pair_align=False)
    assert got == {(c, p): 1 for c, p, _w in ROWS}          # exactly the rows of the counted plan: g_v, g_i, hct5_v, cw_a missing


def test_generator_gives_the_pair_one_depth_and_keeps_named_streams(gunit, monkeypatch):
    got, rep = generate(gunit, monkeypatch)
    assert got == {(c, p): 1 for c, p, _w in ROWS + FIX}    # not j_v, rs_i, launch: named independent streams
    assert {(r["port"], r["was"], r["D"]) for r in rep["pair_aligned"]} == {(p, 0, 1) for _c, p, _w in FIX}
    assert rep["unfixed"] == []


def test_changes_against_the_rows_of_the_plan_are_listed():
    old = [row("l4", "g_d", 320), row("l5", "cw_v", 1), dict(inst="u_y_r", D=1)]
    new = [row("l4", "g_d", 320, D=2), row("l4", "g_v", 1), dict(inst="u_y_r", port="o", D=1)]
    assert RD.row_changes(old, new) == dict(added=["u_gunit_u_l4.g_v[0,0] D1"], removed=["u_gunit_u_l5.cw_v[0,0] D1"],
                                            changed=["u_gunit_u_l4.g_d[0,319] D1->D2"])


def test_check_sees_the_ports_without_a_row(gunit):
    plan, text = gunit
    assert B.check(plan) == []                              # the plan-only check is blind to it
    r = B.check_bound(plan, "gunit__t1", text)
    assert r["status"] == "hit" and len(r["errors"]) == 3, r
    joined = "\n".join(r["errors"])
    for part in ("g_v +0", "g_i +0", "g_d +1", "hct5_b +1, hct5_v +0", "cw_a +0, cw_d +1, cw_v +1"):
        assert part in joined
    assert "j_v" not in joined and "rs_i" not in joined and "launch" not in joined
    plan["partition_types"]["gunit__t1"]["relay_depth"] += [row(*x) for x in FIX]
    r = B.check_bound(plan, "gunit__t1", text)
    assert r["status"] == "clean" and r["errors"] == []


def test_equal_stages_on_a_fixed_slot_are_a_hit(gunit, monkeypatch):
    """a pair check alone passes this: both ports carry the same depth, but the receiver counts the cycles itself"""
    plan, text = gunit
    t = plan["partition_types"]["gunit__t1"]
    m4, m5 = (next(h["module"] for h in t["hard_cores"] if h["inst"].endswith(x)) for x in ("u_l4", "u_l5"))
    t["relay_depth"] = [row("l5", p, w) for p, w in (("cw_v", 1), ("cw_a", 8), ("cw_d", 256))]
    assert B.check_bound(plan, "gunit__t1", text)["errors"] == []
    any_ = re.compile("^cw")
    monkeypatch.setattr(RD, "READ_LOOP", ((re.compile(f"^{m4}$"), any_, re.compile(f"^{m5}$"), any_),))
    r = B.check_bound(plan, "gunit__t1", text)
    assert r["status"] == "hit" and len(r["errors"]) == 3 and all(e.startswith("FIXED-SLOT") for e in r["errors"])


def test_vn_chain_partial_never_gets_a_stage():
    assert RD._is_read_loop("ot_s81sl_vn_a", "c_v", "ot_s81sl_vn_b", "c_v") and RD._is_read_loop("ot_s81sl_vn_a", "c_s", "ot_s81sl_vn_b", "c_s")
    assert not RD._is_read_loop("ot_s81sl_vn_a", "y", "ot_s81sl_vn_b", "y")


def test_check_lists_joins_of_different_sources_and_partial_bit_runs(gunit):
    plan, text = gunit
    t = plan["partition_types"]["gunit__t1"]
    t["relay_depth"] = [row("l4", "g_d", 160)]              # bits 160..319 of the same port without a stage
    r = B.check_bound(plan, "gunit__t1", text)
    assert "g_d +0/1" in r["errors"][0]
    assert [j["sink"] for j in r["joins"]] == ["u_gunit.u_l4"] and set(r["joins"][0]["sources"]) == {"u_gunit.u_l0", "u_gunit.u_l5"}


def test_check_counts_stages_of_a_bound_text(gunit):
    """a text that already carries u_y_xd stages is judged by them, not by the plan's rows"""
    plan, text = gunit
    st = ("    wire [319:0] x_gd;\n    ot_dp_dly #(.W(320), .D(1)) u_y_xd_u_gunit_u_l4_g_d_0_0 (.clk(clk), .d(w_l0_g_d), .q(x_gd));\n")
    staged = text.replace(".g_d(w_l0_g_d)", ".g_d(w_l0_g_d)", 1)
    i = staged.index("dsdv_gunit_l4 u_u")
    staged = staged[:i] + staged[i:].replace(".g_d(w_l0_g_d)", ".g_d(x_gd)", 1)
    staged = staged.replace("\nendmodule", "\n" + st + "endmodule")
    r = B.check_bound(plan, "gunit__t1", staged)
    assert r["counted"] == "u_y_xd stages" and len(r["errors"]) == 1 and "g_d +1" in r["errors"][0] and "g_acc +0" in r["errors"][0]


def test_untraced_core_is_unchecked_not_clean(gunit):
    plan, text = gunit
    plan["partition_types"]["gunit__t1"]["relay_depth"] = []
    r = B.check_bound(plan, "gunit__t1", text.replace("u_u_gunit_u_l5", "u_other"))
    assert r["status"] == "unchecked" and r["notes"]


def test_raised_relay_row_moves_every_pair_it_serves(monkeypatch):
    """a.x -> relay -> b.i and c.i, a.y -> b.j over the limit: the relay is raised for pair (a, b), so pair (a, c) follows"""
    pins = {"a": {"x": {"0": (0.0, 0.0)}, "y": {"0": (0.0, 0.0)}, "z": {"0": (0.0, 0.0)}},
            "b": {"i": {"0": (300.0, 0.0)}, "j": {"0": (500.0, 0.0)}}, "c": {"i": {"0": (300.0, 0.0)}, "k": {"0": (300.0, 0.0)}}}
    mk = lambda core, port, src, via=(): dict(dir="in", core=core, port=port, partner=src, bit_ranges=[[0, 0]],
                                              stages_existing=len(via), via=list(via))
    paths = [mk("b", "i", "a.x", ["u_y_r_0"]), mk("c", "i", "a.x", ["u_y_r_0"]), mk("b", "j", "a.y"), mk("c", "k", "a.z")]
    text = "module t;\n    ot_s81_rly u_y_r_0 (.i(n));\n    m u_a (.x(n));\n    m u_b (.i(n));\n    m u_c (.i(n));\nendmodule\n"
    monkeypatch.setattr(CC, "trace", lambda *a, **k: {"paths": paths})
    monkeypatch.setattr(RD, "_pin_table", lambda hc, plan_dir: pins[hc["inst"]])
    raw = {"partition_types": {"t": {"outline_um": [900.0, 900.0], "hard_cores": [
        dict(inst=i, module="m", origin_um=[600.0, 600.0], outline_um=[40.0, 40.0], pins=1) for i in "abc"]}}}
    rows, rep = RD.type_rows(raw, "t", text, limit=405.0)
    assert {(r["inst"], r["port"]): r["D"] for r in rows} == {("y_r_0", "o"): 1, ("b", "j"): 1, ("c", "k"): 1}


def side(tmp_path, sha, **types):
    f = tmp_path / "p.types.json"
    f.write_text(json.dumps({"schema": G.SCHEMA, "plan_sha256": sha, "types": {k: {"relay_scan": v} for k, v in types.items()}}))
    return f


@pytest.mark.parametrize("state,rc", [("clean", 0), ("no_rows", 0), ("hit", 7), ("unchecked", 7), ("CLEAN", 7), (None, 7)])
def test_gate_states(tmp_path, state, rc):
    plan, kit = tmp_path / "p.json", tmp_path / "kit"
    plan.write_text("{}")
    kit.mkdir()
    side(tmp_path, hashlib.sha256(b"{}").hexdigest(), T=state)
    G.write_kit(kit, "s81", plan, "T")
    r = subprocess.run([sys.executable, "-I", str(HERE / "relay_scan_gate.py"), "check", str(kit)], capture_output=True, text=True)
    assert r.returncode == rc and "RELAY-SCAN" in r.stdout


def test_gate_missing_file_wrong_plan_missing_type_and_refresh(tmp_path):
    plan, kit = tmp_path / "p.json", tmp_path / "kit"
    plan.write_text("{}")
    kit.mkdir()
    sha = hashlib.sha256(b"{}").hexdigest()
    assert G.write_kit(kit, "s81", plan, "T")["relay_scan"] == "unchecked" and G.check(kit)[0] == 7      # no side file
    side(tmp_path, "0" * 64, T="clean")
    assert G.write_kit(kit, "s81", plan, "T")["relay_scan"] == "unchecked"                                 # side file of another plan
    f = side(tmp_path, sha, U="clean")
    assert G.refresh(kit, f)["relay_scan"] == "unchecked"                                                  # type not in it
    f = side(tmp_path, sha, T="clean")
    assert G.refresh(kit, f)["relay_scan"] == "clean" and G.check(kit)[0] == 0
    (kit / G.RECORD).write_text("{")
    assert G.check(kit)[0] == 7
    other = tmp_path / "other"
    other.mkdir()
    assert G.write_kit(other, "qc", plan, "T") is None and G.check(other)[0] == 0


def test_side_file_carries_a_verdict_only_while_the_rows_are_equal(tmp_path):
    t = dict(contents=[dict(inst="u", module="m")], hard_cores=[dict(inst="u.c", module="k", origin_um=[1, 2])], relay_depth=[row("l4", "g_d", 320)])
    plan = {"partition_types": {n: json.loads(json.dumps(t)) for n in ("same", "moved", "rows", "fresh", "bad", "blocked")}}
    plan["partition_types"]["none"] = dict(contents=[])
    key = G.type_key(t)
    (tmp_path / "s.tsv").write_text("# type\tverdict\tkey\tnote\n" + "".join(f"{n}\tclean\t{key}\t\n" for n in ("same", "moved", "rows", "blocked"))
                                    + "fresh\tclean\n" + "bad\thit\t\tg_v before g_d\n")
    (tmp_path / "why.json").write_text(json.dumps([dict(types="^blocked$", why="street trial")]))
    plan["partition_types"]["moved"]["hard_cores"][0]["origin_um"] = [5, 6]     # placement alone keeps the verdict
    plan["partition_types"]["rows"]["relay_depth"][0]["D"] = 2                  # other rows: scanned again
    (tmp_path / "p.json").write_text(json.dumps(plan))
    assert G.main(["x", "side", str(tmp_path / "p.json"), "--scan", str(tmp_path / "s.tsv"), "--reasons", str(tmp_path / "why.json")]) == 0
    types = json.loads((tmp_path / "p.types.json").read_text())["types"]
    assert {k: v["relay_scan"] for k, v in types.items()} == dict(same="clean", moved="clean", rows="unchecked", fresh="unchecked", bad="hit",
                                                                  blocked="clean", none="no_rows")
    assert types["blocked"]["detailed_route"] == "blocked" and types["same"]["detailed_route"] == "ok"
    kit = tmp_path / "kit"
    kit.mkdir()
    assert G.write_kit(kit, "s81", tmp_path / "p.json", "same")["relay_scan"] == "clean"
    (tmp_path / "s.tsv").write_text("same\tmaybe\n")
    with pytest.raises(ValueError):
        G.read_scan(tmp_path / "s.tsv")


@pytest.mark.parametrize("scan", ["no_rows", "clean", "unchecked"])
def test_a_reason_that_is_no_relay_fault_stops_too(tmp_path, scan):
    """a torn service word or a trial street: relay rows are fine, the type must still not reach the detailed route"""
    t = {} if scan == "no_rows" else dict(relay_depth=[row("l4", "g_d", 320)])
    plan, kit, f = tmp_path / "p.json", tmp_path / "kit", tmp_path / "s.tsv"
    plan.write_text(json.dumps({"partition_types": {"svc_lo_T": t}}))
    kit.mkdir()
    f.write_text({"no_rows": "", "clean": f"svc_lo_T\tclean\t{G.type_key(t)}\t\n", "unchecked": "svc_lo_T\tunchecked\tk\ty_v against m_v\n"}[scan])
    why = tmp_path / "why.json"
    why.write_text(json.dumps([dict(types="^svc_lo_", why="torn words")]))
    G.write_side(plan, f, why)
    rec = G.write_kit(kit, "s81", plan, "svc_lo_T")
    assert (rec["relay_scan"], rec["detailed_route"]) == (scan, "blocked") and "torn words" in rec["why"]
    rc, line = G.check(kit)
    assert rc == 7 and "torn words" in line
    out, _ = G.write_side(plan, f, None, tmp_path / "new.types.json")       # the reason is gone: refresh lets the kit go on
    G.refresh(kit, out)
    rc, line = G.check(kit)
    assert rc == (7 if scan == "unchecked" else 0) and "torn words" not in line and (scan != "unchecked" or "y_v against m_v" in line)
    G.write_side(plan, f, why)                                              # and a side file with the reason stops it again
    G.refresh(kit, G.side_file(plan))
    assert G.check(kit)[0] == 7


def _gate_line():
    import gen_phys
    text = next(v for v in vars(gen_phys).values() if isinstance(v, str) and "relay_scan_gate.py check /work" in v)
    a = text.index("  if [ \\$rc = 0 ] && [ -f /work/relay_scan.json ]")
    return text[a:text.index("  if [ \\$rc = 0 ] && [ $GOAL != grt ]; then \\$M $GOAL", a)]


@pytest.mark.parametrize("goal,state,routed,stop", [("route", "hit", False, True), ("route", "clean", False, False), ("grt", "hit", False, False),
                                                    ("cts", "hit", False, False), ("finish", "hit", False, True), ("finish", "hit", True, False)])
def test_run_kit_stops_before_the_detailed_route(tmp_path, goal, state, routed, stop):
    """runs the shell lines of RUN_KIT themselves, with /work mapped to a test kit"""
    kit = tmp_path / "kit"
    (kit / "run/results/asap7/x/base").mkdir(parents=True)
    if routed:
        (kit / "run/results/asap7/x/base/5_2_route.odb").write_text("x")
    (kit / G.RECORD).write_text(json.dumps(dict(type="T", relay_scan=state)))
    (kit / "relay_scan_gate.py").write_text((HERE / "relay_scan_gate.py").read_text())
    body = _gate_line().replace("/work", str(kit))
    script = f'GOAL={goal}\nbash -c "rc=0; \\\n{body}  echo RC=\\$rc"\n'
    r = subprocess.run(["bash", "-c", script], capture_output=True, text=True)
    assert ("RC=7" in r.stdout) == stop and ("RC=0" in r.stdout) == (not stop), (r.stdout, r.stderr)
    assert (kit / "FAIL_route").is_file() == stop


def test_bound_check_cli_exit_codes(gunit, tmp_path):
    plan, text = gunit
    (tmp_path / "plan.json").write_text(json.dumps(plan))
    (tmp_path / "s81p_gunit__t1.sv").write_text(text)
    run = lambda: subprocess.run([sys.executable, "-I", str(HERE / "bundle_depth_check.py"), str(tmp_path / "plan.json"), "--bound",
                                  str(tmp_path)], capture_output=True, text=True)
    r = run()
    assert r.returncode == 1 and "PAIR-DEPTH gunit__t1" in r.stdout, (r.stdout, r.stderr)
    (tmp_path / "s81p_gunit__t1.sv").unlink()
    assert run().returncode == 3
