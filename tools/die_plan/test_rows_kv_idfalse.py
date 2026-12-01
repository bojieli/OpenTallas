"""rows_kv_idfalse + const_false_path SDC/lint form (KV-IDSTRAP)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gen_phys
import rows_kv_idfalse as R
import schema as S


def plan():
    rd = [dict(inst="kvpc0", port="pc__pc", side="sink", bits=[0, 4], D=3), dict(inst="kvpc0", port="pc__pi", D=3),
          dict(inst="kvpc1", port="pc__pc", side="sink", bits=[0, 4], D=3)]
    seats = {f"u_y_xd_kvpc{c}_pc_pc_0_{j}.q": {} for c in (0, 1) for j in range(3)}
    seats["u_y_xd_kvpc0_pc_pi_0_0.q"] = {}
    return dict(clock=dict(core_link_pipe=dict(types=["t3"], modules=dict(pcc=dict(pc__pc=4)))),
                partition_types=dict(
                    t1=dict(relay_depth=rd, relay_rank_sites=seats, hard_cores=[dict(inst="kvpc0"), dict(inst="kvpc1")]),
                    t3=dict(module="t3_part", hard_cores=[dict(inst="kvpc0", module="pcc")])))


def proof(*legs):
    return dict(schema="opentallas.const_id_legs.v1", netlist_sha256="x",
                legs=[dict(module=m, core=c, port=p, width=w, proven=ok) for m, c, p, w, ok in legs])


BASE = dict(clock=dict(core_link_pipe=dict(modules=dict(pcc=dict(pc__pc=2)))))


def test_only_proven_legs_lose_stages_and_seats():
    p = plan()
    done, pipes = R.apply(p, BASE, proof(("t1", "u_kvpc0", "pc__pc", 5, True), ("t1", "u_kvpc1", "pc__pc", 5, False),
                                         ("t3_part", "u_kvpc0", "pc__pc", 5, True)))
    t = p["partition_types"]["t1"]
    assert done["t1"] == dict(legs=1, rows=1, stages=3, seats=3)
    assert [(r["inst"], r["port"]) for r in t["relay_depth"]] == [("kvpc0", "pc__pi"), ("kvpc1", "pc__pc")]
    assert sorted(t["relay_rank_sites"]) == ["u_y_xd_kvpc0_pc_pi_0_0.q"] + [f"u_y_xd_kvpc1_pc_pc_0_{j}.q" for j in range(3)]
    assert t["const_false_path"] == [dict(inst="u_kvpc0", port="pc__pc", width=5)]
    assert pipes == {"pcc.pc__pc": [4, 2]} and p["clock"]["core_link_pipe"]["modules"]["pcc"]["pc__pc"] == 2


def test_one_unproven_instance_keeps_the_leg_and_the_link_pipe():
    p = plan()
    done, pipes = R.apply(p, BASE, proof(("t3_part", "u_kvpc0", "pc__pc", 5, True), ("t3_part", "u_kvpc0", "pc__pc", 5, False)))
    assert done == {} and pipes == {} and p["clock"]["core_link_pipe"]["modules"]["pcc"]["pc__pc"] == 4
    assert "const_false_path" not in p["partition_types"]["t3"]


def test_pins_and_schema():
    t = dict(const_false_path=[dict(inst="u_kvpc0", port="pc__cfg_stack", width=2), dict(inst="u_kvpc1", port="x", width=1)])
    assert gen_phys.const_false_path_pins(t) == ["u_kvpc0/pc__cfg_stack[0]", "u_kvpc0/pc__cfg_stack[1]", "u_kvpc1/x"]
    assert gen_phys.const_false_path_pins({}) == []
    item = S.SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["const_false_path"]
    assert item["items"]["required"] == ["inst", "port", "width"]


def lint_errors(sdc, pins):
    import sdc_lint
    errs = sdc_lint.lint(sdc, period_ps=833.0, insertion_ps=100.0, insertion_tol_ps=20.0, clock_ports=["clk"],
                         inputs=[], outputs=[], const_false_path_pins=pins)
    return [e for e in errs if "const false path" in e or "set_false_path" in e]


def test_lint_accepts_exactly_the_declared_pins():
    pins = ["u_kvpc0/pc__pc[0]", "u_kvpc0/pc__pc[1]"]
    good = f"set_false_path -through [get_pins {{{' '.join(pins)}}}]\n"
    assert lint_errors(good, pins) == []
    assert any("only" in e for e in lint_errors("set_false_path -through [get_pins {u_kvpc0/pc__pc[0] u_x/y}]\n", pins))
    assert any("0 commands" in e for e in lint_errors("", pins))
    assert any("2 commands" in e for e in lint_errors(good + good, pins))
    assert lint_errors(good, None), "an undeclared -through false path must stay refused"
