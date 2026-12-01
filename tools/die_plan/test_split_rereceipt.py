"""C-SPLITREF-RECEIPT-STALE: split_lane_reference re-receipt (proven-equivalent RTL edit) and the fail-loud station hint."""
import hashlib
import json
from pathlib import Path
import shutil
import sys
from types import SimpleNamespace

import pytest
sys.path.insert(0, str(Path(__file__).resolve().parent))
import bind_elab as E
import split_lane_reference_export as X
import native_istations as NI

pytestmark = pytest.mark.skipif(shutil.which("yosys") is None and not (Path.home() / ".local/opentallas-tools/bin/yosys").exists(),
                                reason="yosys not installed")

MOD = """module relay (input wire ck, input wire s, input wire [3:0] a, input wire [3:0] y, output wire [3:0] b);
    reg s_r; reg [3:0] r;
    always @(posedge ck) begin
        s_r <= s;
        r <= s_r ? y : a;
    end
    assign b = r;
endmodule
"""


def _tree(root, text, rel="rtl/relay.sv"):
    p = Path(root) / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text)
    return p


def _ref(root, tree, lanes=None):
    body = E.module_body(Path(tree) / "rtl/relay.sv", "relay")
    r = dict(schema="opentallas.split_lane_reference.v1", lanes=lanes or [{"id": "L1", "drivers": [["u", "q", 0]]}],
             payload_sha256="p" * 64, rtl_sources=[dict(kind="module", module="relay", file="rtl/relay.sv",
                                                         sha256=hashlib.sha256(body.encode()).hexdigest())])
    p = Path(root) / "ref.json"
    p.write_text(json.dumps(r))
    return p


def _run(tmp_path, new_text, **kw):
    old, new = tmp_path / "old", tmp_path / "new"
    _tree(old, MOD)
    _tree(new, new_text)
    ref = _ref(tmp_path, old)
    out = tmp_path / "ref_new.json"
    return ref, out, X.rereceipt(ref, old, new, out, **kw)


def test_whitespace_and_comment_change_is_rereceipted(tmp_path):
    new = MOD.replace("s_r <= s;", "s_r   <=   s; // retimed select\n        /* note */").replace("assign b = r;", "assign b = r ;")
    ref, out, rep = _run(tmp_path, new)
    a, b = json.loads(ref.read_text()), json.loads(out.read_text())
    assert rep["unchanged"] + rep["rewritten"] == 1
    assert b["payload_sha256"] == a["payload_sha256"] and b["lanes"] == a["lanes"]
    nbody = E.module_body(tmp_path / "new/rtl/relay.sv", "relay")
    assert b["rtl_sources"][0]["sha256"] == hashlib.sha256(nbody.encode()).hexdigest()
    assert json.loads(ref.read_text())["rtl_sources"][0]["sha256"] != b["rtl_sources"][0]["sha256"] or rep["rewritten"] == 0
    assert (tmp_path / "ref_new.json.rereceipt.json").is_file()


def test_equivalent_recode_is_rereceipted_and_old_ref_untouched(tmp_path):
    new = MOD.replace("r <= s_r ? y : a;", "r <= ({4{s_r}} & y) | ({4{~s_r}} & a);")
    before = None
    old, newd = tmp_path / "old", tmp_path / "new"
    _tree(old, MOD); _tree(newd, new)
    ref = _ref(tmp_path, old); before = ref.read_bytes()
    out = tmp_path / "o.json"
    rep = X.rereceipt(ref, old, newd, out)
    assert rep["rewritten"] == 1 and rep["modules"] == ["relay"]
    assert ref.read_bytes() == before                      # never in place
    assert json.loads(out.read_text())["rtl_sources"][0]["sha256"] != json.loads(ref.read_text())["rtl_sources"][0]["sha256"]


@pytest.mark.parametrize("edit", [
    lambda m: m.replace("input wire [3:0] a,", "input wire [3:0] a, input wire e,"),      # port added
    lambda m: m.replace("output wire [3:0] b", "output wire [4:0] b").replace("assign b = r;", "assign b = {1'b0, r};"),  # port width
    lambda m: m.replace("r <= s_r ? y : a;", "r <= s_r ? a : y;"),                       # logic changed
    lambda m: m.replace("s_r <= s;", "s_r <= ~s;"),                                       # select inverted
])
def test_port_or_logic_change_is_refused_and_nothing_written(tmp_path, edit):
    old, new = tmp_path / "old", tmp_path / "new"
    _tree(old, MOD); _tree(new, edit(MOD))
    ref = _ref(tmp_path, old)
    out = tmp_path / "o.json"
    with pytest.raises(X.ReceiptRefused):
        X.rereceipt(ref, old, new, out)
    assert not out.exists()


def test_old_tree_must_match_the_receipt(tmp_path):
    old, new = tmp_path / "old", tmp_path / "new"
    _tree(old, MOD); _tree(new, MOD.replace("s_r <= s;", "s_r  <=  s;"))
    ref = _ref(tmp_path, old)
    other = tmp_path / "other"; _tree(other, MOD.replace("r <= s_r ? y : a;", "r <= y;"))
    with pytest.raises(X.ReceiptRefused, match="not the tree"):
        X.rereceipt(ref, other, new, tmp_path / "o.json")


def test_existing_output_is_refused(tmp_path):
    old, new = tmp_path / "old", tmp_path / "new"
    _tree(old, MOD); _tree(new, MOD)
    ref = _ref(tmp_path, old)
    out = tmp_path / "o.json"; out.write_text("{}")
    with pytest.raises(X.ReceiptRefused):
        X.rereceipt(ref, old, new, out)
    with pytest.raises(X.ReceiptRefused):
        X.rereceipt(ref, old, new, ref)


def test_define_gated_edit_proved_for_every_define_set(tmp_path):
    gated = MOD.replace("        r <= s_r ? y : a;", "`ifdef ALT\n        r <= s_r ? a : y;\n`else\n        r <= s_r ? y : a;\n`endif")
    old, new = tmp_path / "old", tmp_path / "new"
    _tree(old, MOD); _tree(new, gated)
    ref = _ref(tmp_path, old)
    X.rereceipt(ref, old, new, tmp_path / "ok.json")                                  # define off: identical logic
    with pytest.raises(X.ReceiptRefused):
        X.rereceipt(ref, old, new, tmp_path / "bad.json", define_sets=[[], ["ALT"]])  # define on changes the logic


def test_station_error_names_the_failed_guard():
    b = SimpleNamespace(errors=["other", "SPLIT_LANE_REFERENCE RTL source body changed: /t/rtl/x.sv (relay)"])
    h = NI.guard_hint(b)
    assert "split_lane_reference guard failed" in h and "RTL source body changed" in h and "--rereceipt" in h
    assert NI.guard_hint(SimpleNamespace(errors=["something else"])) == ""
    assert NI.guard_hint(SimpleNamespace()) == ""


def test_station_check_uses_the_hint():
    text = Path(NI.__file__).read_text()
    assert "expected one outgoing lane'+guard_hint(b)" in text
