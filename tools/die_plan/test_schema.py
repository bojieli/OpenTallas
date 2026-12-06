"""Unit tests for the die_plan schema, loader and validator.   python3 -m pytest -q tools/die_plan/"""
import copy
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import schema  # noqa: E402

EX = json.loads((HERE / "examples" / "tiny_plan.json").read_text())


def errs_of(mut):
    p = copy.deepcopy(EX)
    mut(p)
    return schema.validate(p)


def port(p, pid):
    return next(x for x in p["ports"] if x["id"] == pid)


def test_example_valid():
    assert schema.validate(EX) == []


def test_schema_file_in_sync():
    on_disk = json.loads((HERE / "die_plan.schema.json").read_text())
    assert on_disk == json.loads(json.dumps(schema.SCHEMA)), "run: python3 tools/die_plan/schema.py dump-schema"


def test_jsonschema_agrees():
    try:
        import jsonschema
    except ImportError:
        return
    jsonschema.Draft202012Validator(schema.SCHEMA).validate(EX)


def test_named_tap_site_stamp_schema():
    p = copy.deepcopy(EX)
    clock = next(iter(p["partition_types"].values())).setdefault("clock", {})
    clock["tap_sites_um"] = {"clk_t1": [12.96, 25.92]}
    assert schema.validate(p) == []
    clock["tap_sites_um"]["clk_t1"] = [12.96]
    assert any("tap_sites_um" in error for error in schema.validate(p))


def test_raw_branch_local_reset_consumer_schema():
    p = copy.deepcopy(EX)
    clock = next(iter(p["partition_types"].values())).setdefault("clock", {})
    branch = dict(name="fstart_copy", base="rst_rl_0",
                  stages=[dict(original="rst_rl_1", xy_um=[12.96, 25.92])],
                  consumers=["local_reset:fstart_0"])
    clock["landing_raw_branches"] = [branch]
    assert schema.validate(p) == []
    branch["consumers"] = ["local_reset:fstart_0:1"]
    assert any("landing_raw_branches" in error for error in schema.validate(p))


def test_long_pv_result_relay_scope():
    def with_relay(**overrides):
        plan = copy.deepcopy(EX)
        relay = dict(side="sink", inst="pvN_u_RH_r0", port="ep", D=223, bits=[0, 15])
        relay.update(overrides)
        next(iter(plan["partition_types"].values()))["relay_depth"] = [relay]
        return plan

    assert not schema.validate_structure(with_relay())
    assert schema.validate_structure(with_relay(D=256))
    assert schema.validate_structure(with_relay(side="source"))
    assert schema.validate_structure(with_relay(port="rst_n"))
    assert schema.validate_structure(with_relay(inst="other"))
    assert schema.validate_structure(with_relay(lockup=True))
    assert not schema.validate_structure(with_relay(port="rst_n", D=16))


def test_structure_errors():
    assert any("missing 'die'" in e for e in errs_of(lambda p: p.pop("die")))
    assert any("unknown key" in e for e in errs_of(lambda p: p.update(extra=1)))
    assert any("data_reset" in e for e in errs_of(lambda p: p["reset"].update(data_reset=True)))
    assert any("orient" in e for e in errs_of(lambda p: p["partitions"][0].update(orient="R90")))


def test_unbound_bus():
    def m(p):
        p["ports"] = [x for x in p["ports"] if x["id"] != "c1"]
        p["lanes"] = [x for x in p["lanes"] if x["id"] != "cfg12"]
    e = errs_of(m)
    assert any("pm1: bus 'cfg_o' is unbound" in x for x in e)
    assert any("pm2: bus 'cfg_i' is unbound" in x for x in e)


def test_width_dir_layer():
    assert any("width 32 != src bus" in e for e in errs_of(lambda p: port(p, "x0").update(width=32)))
    assert any("needs out" in e for e in errs_of(lambda p: port(p, "x0")["src"].update(bus="r_i")))
    assert any("a E face needs H" in e for e in errs_of(lambda p: port(p, "x0").update(layers=["M7"])))


def test_lane_continuity_and_membership():
    assert any("must pass one ft slot" in e for e in errs_of(lambda p: p["lanes"][1].update(ports=["x0", "c1"])))
    e = errs_of(lambda p: p["lanes"].append(dict(id="dup", ports=["c0"])))
    assert any("port c0: in 2 lanes" in x for x in e)


def test_latency_and_pins():
    P = schema.Plan(EX)
    # 3 stations per mid slot (R3 <= 405 um, ruling 9.4): x crosses two mid partitions
    assert P.lane_latency("x") == dict(cycles=8, stations=6, boundary=2, faces=3, fixed=0, natural=8, pad=0)
    assert P.lane_latency("r")["cycles"] == 9
    assert P.lane_latency("cfg01")["cycles"] == 2 and P.lane_latency("din")["cycles"] == 1
    pins = P.port_pins("x0")
    assert len(pins) == 65 and len({b for b, _, _ in pins}) == 65   # 64 data + epoch bit 64
    for b, ln, c in pins:
        L = P.layers[ln]
        k = (c - L["offset_um"]) / L["pitch_um"]
        assert abs(k - round(k)) < 1e-6 and 400.0 <= c <= 420.0
        assert ln == ("M6" if b % 2 == 0 else "M4")
    rev = schema.pin_positions(dict(port(EX, "x0"), order="lsb_high"), P.layers)
    assert [c for _, _, c in rev if _ == "M6"] == sorted([c for _, ln, c in rev if ln == "M6"], reverse=True)


def test_window_too_small():
    P = schema.Plan(EX)
    try:
        schema.pin_positions(dict(port(EX, "x0"), window_um=[400.0, 401.0]), P.layers)
    except ValueError as e:
        assert "tracks" in str(e)
    else:
        raise AssertionError("expected ValueError")


def test_orient_frames():
    p = copy.deepcopy(EX)
    p["partitions"][1]["orient"] = "MY"
    P = schema.Plan(p)
    assert P.type_face("pm1", "E") == "W" and P.type_face("pm1", "N") == "N"
    assert P.to_die("pm1", (0.0, 10.0)) == (1728.0, 10.0)
    assert P.to_type("pm1", P.to_die("pm1", (100.0, 200.0))) == (100.0, 200.0)


def _type_geom_plan():
    """the example with every pin window declared on the TYPES (type frame) and none on the ports."""
    p = copy.deepcopy(EX)
    geo = {}
    for pr in p["ports"]:
        for side in ("src", "dst"):
            e = pr[side]
            if e["part"] == "@die":
                continue
            part = next(x for x in p["partitions"] if x["name"] == e["part"])
            df = pr["face"] if side == "src" or pr["src"]["part"] == "@die" else schema.OPP[pr["face"]]
            geo[(part["type"], e["bus"])] = (df, pr["window_um"], pr["layers"])
    for tn, t in p["partition_types"].items():
        for b in t.get("buses", []):
            if (tn, b["name"]) in geo:
                f, w, l = geo[(tn, b["name"])]
                b.update(face=f, window_um=w, layers=l)
        for s in t.get("ft_slots", []):
            fi, wi, li = geo[(tn, s["name"] + "_i")]
            fo, wo, lo = geo[(tn, s["name"] + "_o")]
            s.update(in_window_um=wi, out_window_um=wo, layers=li)
    for pr in p["ports"]:
        if "@die" not in (pr["src"]["part"], pr["dst"]["part"]):
            for k in ("face", "window_um", "layers"):
                pr.pop(k)
    return p


def test_ports_from_type_geometry():
    p = _type_geom_plan()
    assert schema.validate(p) == []
    P = schema.Plan(p)
    assert P.ports["x1"]["window_um"] == [400.0, 420.0] and P.ports["x1"]["face"] == "E"
    assert P.ports["r1"]["face"] == "W" and P.ports["r1"]["_geom_from"] == "src"
    # conflicting declaration on the port itself -> error
    q = copy.deepcopy(p)
    next(x for x in q["ports"] if x["id"] == "x1").update(face="E", window_um=[300.0, 320.0], layers=["M6", "M4"])
    assert any("geometry" in e and "!=" in e for e in schema.validate(q))


def test_mirrored_instances_share_pins():
    """type-declared pins: in all four orients every pin lands on a die track and maps back to the identical
    type-frame pin table (symmetric pin-layer tracks + lattice outline)."""
    p = _type_geom_plan()
    ref = None
    for o in ("R0", "MX", "MY", "R180"):
        q = copy.deepcopy(p)
        next(x for x in q["partitions"] if x["name"] == "pm1")["orient"] = o
        P = schema.Plan(q)
        tab = set()
        for pid in ("x1", "c1", "r2"):           # ports whose src is pm1 -> geometry from pm1's type
            pr = P.ports[pid]
            assert pr["_geom_from"] == "src"
            x0, y0, x1, y1 = P.rect("pm1")
            for bit, ln, c in P.port_pins(pid):
                L = P.layers[ln]
                k = (c - L["offset_um"]) / L["pitch_um"]
                assert abs(k - round(k)) < 1e-4, (o, pid, bit, c)          # on a die track
                df = pr["face"]
                pt = ((x1 if df == "E" else x0), c) if df in "EW" else (c, (y1 if df == "N" else y0))
                tx, ty = P.to_type("pm1", pt)
                tab.add((pid, bit, ln, round(ty if df in "EW" else tx, 4)))
        if ref is None:
            ref = tab
        assert tab == ref, o


def q_port(p, pid):
    return next(x for x in p["ports"] if x["id"] == pid)


def test_exact_per_type_dead_input_contract_schema():
    plan = copy.deepcopy(EX)
    tn = next(iter(plan['partition_types']))
    decl = dict(module='leaf', parameters={'FM_GI':"4'b0001"}, ports={'gi_d':[[0,31]]},
                proof='results/dead/proof.json', source='rtl/leaf.sv', module_sha256='0'*64)
    plan['partition_types'][tn]['dead_inputs']=[decl]
    assert schema.validate(plan)==[]
    decl['ports']['gi_d']=[[-1,31]]
    assert schema.validate(plan)


def test_turn_slot_declares_different_end_layers_and_orders():
    p = copy.deepcopy(EX)
    slot = p['partition_types']['mid']['ft_slots'][0]
    slot.update(in_face='S', out_face='E', in_window_um=[10, 30], out_window_um=[40, 60],
                in_layers=['M5', 'M7'], out_layers=['M4', 'M6'],
                in_order='lsb_high', out_order='lsb_low')
    model = schema.Plan(p)
    assert model._type_geom('pm1', 'fx_i') == ('S', [10, 30], ['M5', 'M7'], 'lsb_high')
    assert model._type_geom('pm1', 'fx_o') == ('E', [40, 60], ['M4', 'M6'], 'lsb_low')


def test_turn_slot_legacy_layer_fallback_is_preserved():
    p = copy.deepcopy(EX)
    slot = p['partition_types']['mid']['ft_slots'][0]
    slot.update(in_window_um=[10, 30], out_window_um=[40, 60], layers=['M4', 'M6'], order='lsb_high')
    model = schema.Plan(p)
    assert model._type_geom('pm1', 'fx_i')[2:] == (['M4', 'M6'], 'lsb_high')
    assert model._type_geom('pm1', 'fx_o')[2:] == (['M4', 'M6'], 'lsb_high')
    slot['in_layers'] = ['M5', 'M7']
    assert model._type_geom('pm1', 'fx_o')[2:] == (['M4', 'M6'], 'lsb_high')


def test_param_class_split_provenance_keys_allowed():
    # DIE-QC-97 11-09 (KW-FIX-43 ALERT 11:02): __pv clones from param_class_split.py carry these two keys
    P = schema.SCHEMA['properties']['partition_types']['additionalProperties']['properties']
    assert P['param_base_type']['type'] == 'string'
    assert P['param_set']['type'] == 'object'
    on_disk = json.loads((HERE / 'die_plan.schema.json').read_text())
    assert 'param_set' in on_disk['properties']['partition_types']['additionalProperties']['properties']


def test_port_buf_at_pin_bool():
    # S81-SVCRS-3 11-10: partition_types[*].port_buf_at_pin is a bool (gen_phys opt-in); a non-bool is refused
    name = next(iter(EX["partition_types"]))
    assert errs_of(lambda p: p["partition_types"][name].__setitem__("port_buf_at_pin", True)) == []
    assert errs_of(lambda p: p["partition_types"][name].__setitem__("port_buf_at_pin", "yes")) != []
