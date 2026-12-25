"""C-RERECEIPT-CHILD: a wrapper module is proven with its unchanged child sources; a changed child or logic refuses."""
import shutil

import pytest

import split_lane_reference_export as X

CHILD = "module kid(input logic a, output logic y); assign y = ~a; endmodule\n"
OLD = "module top(input logic a, output logic y); kid u(.a(a), .y(y)); endmodule\n"
SAME = "module top(input logic a, output logic y); logic w; kid u(.a(a), .y(w)); assign y = w; endmodule\n"
DIFF = "module top(input logic a, output logic y); logic w; kid u(.a(a), .y(w)); assign y = ~w; endmodule\n"
HAVE = shutil.which("yosys") or (X.Path.home() / ".local/opentallas-tools/bin/yosys").is_file()
needs_yosys = pytest.mark.skipif(not HAVE, reason="no yosys")


def _trees(tmp_path, new_top, new_child=CHILD):
    for name, top, kid in (("old", OLD, CHILD), ("new", new_top, new_child)):
        d = tmp_path / name / "rtl" / "x"
        d.mkdir(parents=True)
        (d / "top.sv").write_text(top)
        (d / "kid.sv").write_text(kid)
    return tmp_path / "old", tmp_path / "new"


def _prove(old, new):
    return X.prove_module_equivalent(old / "rtl/x/top.sv", new / "rtl/x/top.sv", "top", trees=(old, new))


@needs_yosys
def test_unchanged_child_is_read_and_equivalence_proven(tmp_path):
    assert _prove(*_trees(tmp_path, SAME)) in (X.EQUIV, X.MITER)


@needs_yosys
def test_changed_logic_refuses(tmp_path):
    with pytest.raises(X.ReceiptRefused, match="not proven equivalent"):
        _prove(*_trees(tmp_path, DIFF))


@needs_yosys
def test_changed_child_refuses(tmp_path):
    with pytest.raises(X.ReceiptRefused, match="differs between the trees"):
        _prove(*_trees(tmp_path, SAME, CHILD.replace("~a", "a")))


MEM_CHILD = """module kid(input logic ck, input logic a, output logic y);
  logic m [0:1];
  always_ff @(posedge ck) m[a] <= ~a;
  assign y = m[a];
endmodule
"""


@needs_yosys
def test_child_with_a_memory_is_mapped_for_the_proof(tmp_path):
    top = "module top(input logic ck, input logic a, output logic y); kid u(.ck(ck), .a(a), .y(y)); endmodule\n"
    for name, body in (("old", top), ("new", top.replace("endmodule", "wire unused = a; endmodule"))):
        d = tmp_path / name / "rtl" / "x"
        d.mkdir(parents=True)
        (d / "top.sv").write_text(body)
        (d / "kid.sv").write_text(MEM_CHILD)
    assert _prove(tmp_path / "old", tmp_path / "new") in (X.EQUIV, X.MITER)


@needs_yosys
def test_an_extra_port_refuses(tmp_path):
    new = SAME.replace("output logic y);", "output logic y, output logic z);").replace("assign y = w;", "assign y = w; assign z = w;")
    with pytest.raises(X.ReceiptRefused, match="not proven equivalent"):
        _prove(*_trees(tmp_path, new))
