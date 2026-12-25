"""hd_host_w boot identity (12-25): the generator refuses the core's "not set" defaults, and
wires landed:<bus> to the bus's own landing ring."""
import pytest

import gen_rtl as G
from clock_landings import Landings, LandingError
from test_landing_dormant import CF_BODY, dormant_vehicle

CORE = "ot_s81hd_host_w_core"
REAL = dict(LOCAL_STAGE=1, LOCAL_RANK=0, PHASE_BOUND=1, CLOCK_RESET_ID="64'h5381C7C0DE1021", BOOT_HEADER_EDGE=2501, BOOT_COMMIT_EDGE=2511)


def check(params, bind=None):
    G.check_boot_identity("hd_host_w", dict(inst="u_core", module=CORE, params=params), bind or {})


def test_real_parameters_pass():
    check(REAL)


@pytest.mark.parametrize("params", [{}, None, dict(ID_RECORD=0)])
def test_defaults_are_refused(params):
    with pytest.raises(G.GenError, match="boot identity not set .*LOCAL_STAGE.*BOOT_COMMIT_EDGE"):
        check(params)


@pytest.mark.parametrize("key,value", [("LOCAL_STAGE", 255), ("LOCAL_RANK", 4), ("PHASE_BOUND", 0), ("CLOCK_RESET_ID", "64'd0"),
                                       ("BOOT_HEADER_EDGE", "48'hffffffffffff"), ("BOOT_COMMIT_EDGE", "48'hffff_ffff_ffff")])
def test_each_unset_value_alone_is_refused(key, value):
    with pytest.raises(G.GenError, match=f"boot identity not set .*{key}"):
        check(dict(REAL, **{key: value}))
    with pytest.raises(G.GenError, match=key):
        check({k: v for k, v in REAL.items() if k != key})


def test_identity_from_the_record_passes():
    check(dict(ID_RECORD=1), dict(link_ok_i="landed:coll_i0"))


@pytest.mark.parametrize("bind", [{}, dict(link_ok_i="rst_n")])
def test_record_form_needs_the_landing_ready(bind):
    with pytest.raises(G.GenError, match="link_ok_i"):
        check(dict(ID_RECORD=1), bind)


def test_landed_ok_follows_the_ring():
    p, t, _ = dormant_vehicle()
    mark = "    wire landed_ok_{} = 1'b1;\n"
    assert mark.format("z") not in Landings(p, t).type_rtl("C", CF_BODY)
    text = CF_BODY.replace("endmodule", mark.format("z") + mark.format("f_i") + "endmodule", 1)
    out = Landings(p, t).type_rtl("C", text)
    assert out != text and "landed_ok_z = 1'b1" not in out
    for b in ("z", "f_i"):
        assert out.count(f"    wire landed_ok_{b} = landing_ready_{b} && !landing_fault_{b};") == 1
        assert out.index(f"u_cland_{b} (") < out.index(f"wire landed_ok_{b} =")


def test_landed_ok_without_a_ring_is_refused():
    p, t, _ = dormant_vehicle()
    text = CF_BODY.replace("endmodule", "    wire landed_ok_nope = 1'b1;\nendmodule", 1)
    with pytest.raises(LandingError, match="landed:nope"):
        Landings(p, t).type_rtl("C", text)


def test_wrapper_emits_the_check_and_the_ready_wire(tmp_path):
    """The plain wrapper (no landing) holds the wire at 1; the defaults of the real core name stop the generator."""
    import copy
    import json
    from pathlib import Path
    raw = json.loads((Path(G.__file__).resolve().parent / "examples/tiny_plan.json").read_text())
    t = raw["partition_types"]["mid"]
    bus = next(b["name"] for b in t["buses"] if b["dir"] == "in")
    t["contents"][0].setdefault("bind", {})["link_ok_i"] = f"landed:{bus}"
    text = next(f for f in G.write_rtl(copy.deepcopy(raw), tmp_path / "a") if "mid" in f.name and "_top" not in f.name).read_text()
    assert f"wire landed_ok_{bus} = 1'b1;" in text and f".link_ok_i(landed_ok_{bus})" in text
    t["contents"][0]["module"] = CORE
    with pytest.raises(G.GenError, match="boot identity not set"):
        G.write_rtl(raw, tmp_path / "b")
