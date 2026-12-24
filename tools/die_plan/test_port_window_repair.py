"""Tests for port_window_repair: the PIN-GAP window-gap guard (pure functions) and an end-to-end run on a tiny plan
(move_tx, run(), main()) with a stub schema module (the real schema.validate needs a full plan).
Run: python3 -I tools/die_plan/test_port_window_repair.py"""
import copy, importlib.util, json, os, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("port_window_repair", os.path.join(HERE, "port_window_repair.py"))
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

STUB = '''
DIE_PART = "@die"
class Plan:
    def __init__(self, raw, path=None): self.raw = raw; self.types = raw["partition_types"]
def _decl(P, pr, side):
    part = {p["name"]: p for p in P.raw["partitions"]}[pr[side]["part"]]
    t = P.types[part["type"]]
    for b in t["buses"]:
        if b["name"] == pr[side]["bus"]:
            x0 = part["origin_um"][0]
            return (b["face"], [x0 + b["window_um"][0], x0 + b["window_um"][1]], list(b["layers"]), "lsb_low")
def port_geom_decls(P, pr):
    return [("src type", _decl(P, pr, "src")), ("dst type", _decl(P, pr, "dst"))]
def port_geom_conflicts(P, pr):
    d = port_geom_decls(P, pr)
    return [(na, ga, nb, gb) for (na, ga), (nb, gb) in zip(d, d[1:])
            if ga[0] != gb[0] or ga[2] != gb[2] or any(abs(x - y) > 1e-6 for x, y in zip(ga[1], gb[1]))]
def validate(raw): return []
'''


def bus(name, win, face="N", layers=("M7",)):
    return {"name": name, "face": face, "layers": list(layers), "window_um": list(win)}


def tiny(b_i=(120.0, 130.0), extra_b=()):
    """A: bus o at die x 100-110.  B: bus i at b_i.  One port A.o -> B.i whose windows disagree (B.i is 20 um off)."""
    return {
        "partition_types": {
            "A": {"outline_um": [500.0, 500.0], "buses": [bus("o", (100.0, 110.0))]},
            "B": {"outline_um": [500.0, 500.0], "buses": [bus("i", b_i)] + [bus(*e) for e in extra_b]},
        },
        "partitions": [{"name": "a1", "type": "A", "origin_um": [0.0, 0.0]}, {"name": "b1", "type": "B", "origin_um": [0.0, 600.0]}],
        "ports": [{"id": "p1", "src": {"part": "a1", "bus": "o"}, "dst": {"part": "b1", "bus": "i"}}],
    }


def stub_schema():
    d = tempfile.mkdtemp(prefix="pwr_stub_")
    open(os.path.join(d, "schema.py"), "w").write(STUB)
    return d


def schema_of(d):
    sp = importlib.util.spec_from_file_location("stub_schema", os.path.join(d, "schema.py"))
    S = importlib.util.module_from_spec(sp); sp.loader.exec_module(S)
    return S


def ctx(raw):
    S = schema_of(stub_schema())
    P = S.Plan(raw); P.types = raw["partition_types"]
    ptype = {p["name"]: p["type"] for p in raw["partitions"]}
    pname = {p["name"]: p for p in raw["partitions"]}
    insts = {}
    for n, tn in ptype.items():
        insts.setdefault(tn, []).append(n)
    by_end = {}
    for pr in raw["ports"]:
        for side in ("src", "dst"):
            by_end.setdefault((pr[side]["part"], pr[side]["bus"]), []).append((pr, side))
    return S, P, dict(ptype=ptype, by_end=by_end, pname=pname, insts=insts)


# ---- guard, pure -------------------------------------------------------------------------------------------------
def typ(w_a, w_b, layers_b=("M7",), face_b="N"):
    return {"buses": [bus("a", w_a), bus("b", w_b, face_b, layers_b)]}


def refuse(old, new):
    return m.pin_gap_refuse({"partition_types": {"T": new}}, {"T": old})


def test_gap_below_72nm_refused_and_72nm_exactly_allowed():
    old = typ((0, 1.0), (1.2, 2.0))
    r = refuse(old, typ((0, 1.0), (1.0719, 2.0)))                    # 71.9 nm
    assert r and "71.9 nm" in r, r
    assert refuse(old, typ((0, 1.0), (1.072, 2.0))) is None          # exactly 72 nm (float noise tolerated)
    assert refuse(old, typ((0, 1.0), (1.0721, 2.0))) is None         # 72.1 nm
    noisy_old = typ((0, 12.345), (30.0, 40.0))
    assert (12.417 - 12.345) * 1000 < 72                                 # float noise: this exact-72 nm gap computes just below 72
    assert refuse(noisy_old, typ((0, 12.345), (12.417, 20.0))) is None  # still allowed


def test_other_layer_or_face_not_checked_and_not_narrowed_not_blamed():
    old = typ((0, 1.0), (1.2, 2.0))
    assert refuse(old, typ((0, 1.0), (1.05, 2.0), layers_b=("M3",))) is None
    assert refuse(old, typ((0, 1.0), (1.05, 2.0), face_b="S")) is None
    already = typ((0, 1.0), (1.05, 2.0))
    assert refuse(already, copy.deepcopy(already)) is None


# ---- move_tx / run / main on a tiny plan -----------------------------------------------------------------------
def test_run_fixes_unrouted_pair_by_moving_the_dst_window():
    raw = tiny(); S, P, X = ctx(raw)
    out, rep = m.run(raw, set(), S, frozenset())
    assert [f["port"] for f in rep["fixed"]] == ["p1"] and not rep["named"], rep
    assert out["partition_types"]["B"]["buses"][0]["window_um"] == [100.0, 110.0]
    assert out["partition_types"]["A"]["buses"][0]["window_um"] == [100.0, 110.0]


def test_move_tx_refuses_a_routed_type_and_leaves_the_plan_unchanged():
    raw = tiny(); S, P, X = ctx(raw); before = copy.deepcopy(raw)
    r = m.move_tx(raw, P, S, "b1", "i", 100.0, {"B"}, frozenset(), X)
    assert isinstance(r, str) and "routed" in r, r
    assert raw == before


def test_run_names_both_routed():
    raw = tiny(); S, P, X = ctx(raw)
    out, rep = m.run(raw, {"A", "B"}, S, frozenset())
    assert [n["why"] for n in rep["named"]] == ["BOTH_ROUTED"] and not rep["fixed"], rep


def test_run_moves_only_the_unrouted_end():
    raw = tiny(); S, P, X = ctx(raw)
    out, rep = m.run(raw, {"A"}, S, frozenset())          # A routed: B must move to A, A stays
    assert out["partition_types"]["A"]["buses"][0]["window_um"] == [100.0, 110.0]
    assert out["partition_types"]["B"]["buses"][0]["window_um"] == [100.0, 110.0]
    raw = tiny(); S, P, X = ctx(raw)
    out, rep = m.run(raw, {"B"}, S, frozenset())          # B routed: A must move to B
    assert out["partition_types"]["A"]["buses"][0]["window_um"] == [120.0, 130.0], rep
    assert out["partition_types"]["B"]["buses"][0]["window_um"] == [120.0, 130.0]


def test_move_tx_calls_the_72nm_refusal_and_reverts():
    raw = tiny(extra_b=[("j", (300.0, 310.0))]); S, P, X = ctx(raw); before = copy.deepcopy(raw)
    saw = []
    real = m.pin_gap_refuse
    m.pin_gap_refuse = lambda r, snap: (saw.append(sorted(snap)), "forced 72 nm refusal")[1]
    try:
        r = m.move_tx(raw, P, S, "b1", "i", 100.0, set(), frozenset(), X)
    finally:
        m.pin_gap_refuse = real
    assert r == "forced 72 nm refusal" and saw == [["B"]], (r, saw)
    assert raw == before                                   # the move was reverted
    out, rep = m.run(copy.deepcopy(before), set(), S, frozenset())    # without the forced refusal the same move is made
    assert rep["fixed"], rep


def test_main_writes_output_and_refuses_an_existing_output_file():
    d = tempfile.mkdtemp(prefix="pwr_main_"); st = stub_schema()
    plan, routed, out = (os.path.join(d, n) for n in ("plan.json", "routed.txt", "out.json"))
    json.dump(tiny(), open(plan, "w")); open(routed, "w").write("# none\nZ\n")
    assert m.main([plan, out, "--routed", routed, "--tools", st]) == 0
    got = json.load(open(out))
    assert got["partition_types"]["B"]["buses"][0]["window_um"] == [100.0, 110.0]
    assert json.load(open(plan)) == tiny()                 # input untouched
    before = open(out).read()
    assert m.main([plan, out, "--routed", routed, "--tools", st]) == 2
    assert open(out).read() == before


if __name__ == "__main__":
    fails = 0
    for k, f in sorted(globals().items()):
        if k.startswith("test_"):
            try:
                f(); print("ok  ", k)
            except Exception as e:
                fails += 1; print("FAIL", k, repr(e))
    sys.exit(1 if fails else 0)
