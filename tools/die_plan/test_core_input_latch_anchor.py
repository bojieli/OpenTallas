"""C-LOCKUP-NET-UNREPAIRED: clock.core_input_lockup.anchor_latch (default off) -> gen_phys.core_input_latch_anchor, latch-only core_input_anchor hook."""
import importlib.util, json, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
spec = importlib.util.spec_from_file_location("gen_phys", HERE / "gen_phys.py")
G = importlib.util.module_from_spec(spec); sys.modules["gen_phys"] = G; spec.loader.exec_module(G)


def raw(**lk):
    return {"clock": {"core_input_lockup": dict({"modules": {"m": ["x"]}}, **lk)}}


def test_default_off_and_types():
    assert G.core_input_latch_anchor(raw(types=["a"]), "a") is False            # key absent = off
    assert G.core_input_latch_anchor(raw(types=["a"], anchor_latch=False), "a") is False
    assert G.core_input_latch_anchor(raw(types=["a"], anchor_latch=True), "a") is True
    assert G.core_input_latch_anchor(raw(types=["a"], anchor_latch=True), "b") is False
    assert G.core_input_latch_anchor({}, "a") is False


def test_all_except():
    r = raw(all=True, **{"except": ["z"]}, anchor_latch=True)
    assert G.core_input_latch_anchor(r, "a") is True and G.core_input_latch_anchor(r, "z") is False
    assert G.core_input_latch_anchor(raw(all=True, anchor_latch="yes"), "a") is False   # only boolean True


def test_schema_accepts_key():
    import schema as S
    props = S.SCHEMA["properties"]["clock"]["properties"]["core_input_lockup"]["properties"]
    assert props["anchor_latch"] == {"type": "boolean"}


def test_generator_hook_is_latch_only():
    src = (HERE / "gen_phys.py").read_text()
    m = re.search(r"    elif core_input_latch_anchor\(P\.raw, tn\):\n(.*?)\n    if r8_core_seat_on", src, re.S)
    assert m, "anchor_latch branch missing"
    body = m.group(1)
    assert "core_input_anchor.tcl" in body and "CORE_INPUT_PLACE_ANCHOR" in body
    assert "core_input_chain" not in body and "core_input_q_reseat" not in body       # no pipe chain spread, no Q reseat
    # branch is the elif of the pipe form: a pipe type is never double-hooked
    assert re.search(r"    if core_input_place\(P\.raw, tn\):\n(?:.*\n)*?    elif core_input_latch_anchor", src)
