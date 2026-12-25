"""pair_cdc: text form, refusals, and the bind / schema hooks."""
import json
import sys
from pathlib import Path
import pytest
sys.path.insert(0, str(Path(__file__).resolve().parent))
import pair_cdc as P

T = """module t_part (
    input  wire clk,
    input  wire arst_n,
    output wire [1:0] y
);
    wire e, r;
    ot_dp_dly #(.W(1), .D(5)) u_d5_epoch_o (.clk(clk), .d(a), .q(e));
    ot_dp_dly #(.W(1), .D(5)) u_d5_epoch_o2 (.clk(clk), .d(a), .q(r));
endmodule
"""


def test_absent_is_identical():
    assert P.apply(T, None) is T and P.apply(T, {}) is T and P.die_ports({"a": {}}, ["a"]) == []


def test_cells_change_only_the_named_line():
    o = P.apply(T, {"cells": [{"inst": "u_d5_epoch_o", "cell": "ot_pair_strobe_rx"}]})
    diff = [(a, b) for a, b in zip(T.split("\n"), o.split("\n")) if a != b]
    assert diff == [("    ot_dp_dly #(.W(1), .D(5)) u_d5_epoch_o (.clk(clk), .d(a), .q(e));",
                     "    ot_pair_strobe_rx #(.W(1), .D(5)) u_d5_epoch_o (.clk(clk), .d(a), .q(e));")]


@pytest.mark.parametrize("row,msg", [
    ({"cells": [{"inst": "u_nope", "cell": "ot_pair_rst_rx"}]}, "0 ot_dp_dly"),
    ({"cells": [{"inst": "u_d5_epoch_o", "cell": "ot_dp_st"}]}, "unknown cell"),
    ({"cells": [{"inst": "u_d5_epoch_o", "cell": "ot_pair_rst_rx"}] * 2}, "named twice")])
def test_refusals(row, msg):
    with pytest.raises(P.PairCdcError, match=msg):
        P.apply(T, row)


def test_too_shallow():
    with pytest.raises(P.PairCdcError, match="below the 4"):
        P.apply(T.replace(".D(5)", ".D(3)"), {"cells": [{"inst": "u_d5_epoch_o", "cell": "ot_pair_strobe_rx"}]})


def test_ckrst_ports_and_single_receiver():
    row = {"ckrst": {"inst": "u_kv_ckrst", "flush": 512}}
    o = P.apply(T, row)
    assert o.count("u_kv_ckrst") == 1 and o.index("bump_kv_ck_pad_i,") < o.index("    input  wire clk")
    with pytest.raises(P.PairCdcError, match="already used"):
        P.apply(o, row)
    assert len(P.die_ports({"a": {"pair_cdc": row}, "b": {}}, ["a", "b"])) == 4
    with pytest.raises(P.PairCdcError, match="more than one"):
        P.die_ports({"a": {"pair_cdc": row}, "b": {"pair_cdc": row}}, ["a", "b"])


def test_schema_takes_the_row_and_refuses_a_typo():
    import jsonschema
    import schema
    s = schema.SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["pair_cdc"]
    jsonschema.validate({"cells": [{"inst": "u_a", "cell": "ot_pair_strobe_tx"}], "ckrst": {"inst": "u_b"}}, s)
    with pytest.raises(jsonschema.ValidationError):
        jsonschema.validate({"cells": [{"inst": "u_a", "cell": "ot_pair_strobe"}]}, s)


def test_port_form_equals_the_bump_ports():
    """gen_phys writes a pad pin as `name[0]`: the port must be a one-bit vector, exactly as bind.py writes bump ports."""
    src = (Path(__file__).resolve().parent / "bind.py").read_text()
    form = """f"    {b['dir']:6} wire [{b['width'] - 1}:0] {b['dport']}\""""
    assert src.count(form) == 1 and "pair_cdc.port_text(d, n)" in src
    o = P.apply(T, {"ckrst": {"inst": "u_kv_ckrst"}})
    for d, n in P.CKRST_PORTS:
        b = dict(dir=d, width=1, dport=n)
        assert eval(form) == "    " + P.port_text(d, n) and eval(form) + "," in o.split("\n")
