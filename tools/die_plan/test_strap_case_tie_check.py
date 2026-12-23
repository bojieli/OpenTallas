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
