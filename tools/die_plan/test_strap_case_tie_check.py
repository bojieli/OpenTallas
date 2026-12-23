import json

import pytest

import strap_case_tie_check as C

TIES = {"schema": "opentallas.strap_tie.v1", "ties": [
    {"inst": "a", "pin": "strap_rst_ph[0]", "net": "VDD"},
    {"inst": "a", "pin": "strap_k[0]", "net": "VDD"}, {"inst": "a", "pin": "strap_k[1]", "net": "VSS"},
    {"inst": "z", "pin": "strap_rst_ph[0]", "net": "VSS"}]}


def vals(**kw):
    d = {"t": {"a": {"strap_rst_ph": "1'b1", "strap_k": "2'b01"}}}
    d["t"]["a"].update(kw)
    return d


def run(v, t=TIES, only=None):
    rows, extra = C.check(v, t, only)
    return C.summarize(rows, extra), rows


def test_all_tied_green_and_scalar_and_msb_order():
    s, rows = run(vals())
    assert (s["OK"], s["MISSING"], s["WRONG"], s["red"]) == (3, 0, 0, False)
    assert {(r["pin"], r["bit"]): r["want"] for r in rows}[("strap_k", 1)] == "VSS"     # msb first: '01' -> bit1 = 0


def test_missing_tie_row_is_red():
    v = {"t": {"b": {"strap_rst_ph": "1'b1"}}}
    s, _ = run(v)
    assert s["red"] and s["MISSING"] == 1 and s["not_ok"][0]["inst"] == "b"


def test_wrong_net_is_red():
    s, _ = run(vals(strap_rst_ph="1'b0"))
    assert s["red"] and s["WRONG"] == 1


def test_bit_order_swapped_is_red():
    s, _ = run(vals(strap_k="2'b10"))
    assert s["red"] and s["WRONG"] == 2


def test_extra_row_is_information_only():
    s, _ = run(vals())
    assert s["extra_tie_rows"] == 1 and not s["red"]       # the 'z' row has no constant in the values


def test_only_filter_and_empty_selection_is_input_error():
    s, rows = run(vals(), only=r"^strap_rst_ph$")
    assert s["bits"] == 1
    with pytest.raises(C.InputError):
        run(vals(), only="^nothing$")
    with pytest.raises(C.InputError):
        run({})


def test_unsized_value_refused():
    with pytest.raises(C.InputError):
        run(vals(strap_rst_ph="1"))


def test_cli_exit_codes(tmp_path):
    v = tmp_path / "v.json"; t = tmp_path / "t.json"
    t.write_text(json.dumps(TIES))
    v.write_text(json.dumps(vals()))
    assert C.main(["--values", str(v), "--ties", str(t)]) == 0
    v.write_text(json.dumps({"t": {"b": {"strap_rst_ph": "1'b1"}}}))
    out = tmp_path / "o.json"
    assert C.main(["--values", str(v), "--ties", str(t), "--out", str(out)]) == 1
    assert json.loads(out.read_text())["summary"]["red"]
    t.write_text(json.dumps({"schema": "other", "ties": []}))
    assert C.main(["--values", str(v), "--ties", str(t)]) == 2


def ties(*rows):
    return {"schema": "opentallas.strap_tie.v1", "ties": [dict(inst=i, pin=p, net=n) for i, p, n in rows]}


def one(val, *rows, pin="strap_x"):
    s, r = run({"t": {"a": {pin: val}}}, ties(*rows))
    return s, r


def test_conflicting_rows_red_in_both_orders():
    for rows in ((("a", "strap_x[0]", "VDD"), ("a", "strap_x[0]", "VSS")), (("a", "strap_x[0]", "VSS"), ("a", "strap_x[0]", "VDD"))):
        s, _ = one("1'b1", *rows)
        assert s["red"] and s["CONFLICT"] == 1


def test_width1_pin_and_indexed_pin_on_both_rails_is_conflict_either_order():
    for rows in ((("a", "strap_x", "VDD"), ("a", "strap_x[0]", "VSS")), (("a", "strap_x[0]", "VSS"), ("a", "strap_x", "VDD"))):
        s, _ = one("1'b1", *rows)
        assert s["red"] and s["CONFLICT"] == 1


def test_bare_pin_row_counts_for_width_one_only():
    s, _ = one("1'b1", ("a", "strap_x", "VDD"))
    assert not s["red"] and s["OK"] == 1
    s, _ = one("2'b11", ("a", "strap_x", "VDD"), ("a", "strap_x[0]", "VDD"), ("a", "strap_x[1]", "VDD"))
    assert not s["red"] and s["extra_tie_rows"] == 1               # a bare row is not a bit of a 2-bit strap
    s, _ = one("2'b11", ("a", "strap_x", "VDD"))
    assert s["MISSING"] == 2


def test_beyond_declared_width_is_red():
    s, _ = one("1'b1", ("a", "strap_x[0]", "VDD"), ("a", "strap_x[3]", "VDD"))
    assert s["red"] and s["BEYOND_WIDTH"] == 1


def test_sized_width_must_match_bits():
    with pytest.raises(C.InputError):
        one("3'b11", ("a", "strap_x[0]", "VDD"))


@pytest.mark.parametrize("v,t", [
    ({"t": {"a": {"strap_x": "1'b1"}}}, {"schema": "opentallas.strap_tie.v1", "ties": [{"inst": "a", "pin": "strap_x[0]"}]}),
    ([], TIES), ({"t": {"a": {"strap_x": "1'b1"}}}, []), ({"t": {}}, TIES), ({"t": {"a": {}}}, TIES),
    ({"t": {"a": {"strap_x": "1'b1"}}}, {"ties": "no"}),
    ({"t": {"a": {"strap_rst_ph": "1'b1"}, "b": {}}}, TIES), ({"t": {"a": {"strap_rst_ph": "1'b1"}}, "u": {}}, TIES)])
def test_malformed_input_is_input_error_not_red(v, t):
    with pytest.raises(C.InputError):
        C.check(v, t)


def test_cli_malformed_files_exit_2(tmp_path):
    v = tmp_path / "v.json"; t = tmp_path / "t.json"
    v.write_text("[]"); t.write_text(json.dumps(TIES))
    assert C.main(["--values", str(v), "--ties", str(t)]) == 2
    v.write_text(json.dumps(vals())); t.write_text(json.dumps({"schema": "opentallas.strap_tie.v1", "ties": [{"inst": "a", "pin": "p"}]}))
    assert C.main(["--values", str(v), "--ties", str(t)]) == 2
