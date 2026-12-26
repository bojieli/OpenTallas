"""C-RERECEIPT-CHANGED-CHILD: a child changed on purpose is proven together with its parent; everything unproven refuses."""
import hashlib
import json
import shutil

import pytest

import bind_elab as E
import split_lane_reference_export as X

HAVE = shutil.which(X._yosys()) or X.Path(X._yosys()).is_file()
pytestmark = pytest.mark.skipif(not HAVE, reason="no yosys")

TOP = "module top(input wire ck, input wire [3:0] a, output wire [3:0] y);\n kid u(.ck(ck), .a(a), .y(y));\nendmodule\n"
KID = "module kid(input wire ck, input wire [3:0] a, output reg [3:0] y);\n always @(posedge ck) y <= a;\nendmodule\n"
# new parent: a parameter behind a switch; new child: one more stage behind a switch
TOP2 = """module top
`ifdef DEEP
 #(parameter integer N=1)
`else
 #(parameter integer N=0)
`endif
 (input wire ck, input wire [3:0] a, output wire [3:0] y);
 wire [3:0] w; kid u(.ck(ck), .a(a), .y(w));
 generate if (N>0) begin : g_n reg [3:0] r; always @(posedge ck) r <= w; assign y = r; end
 else begin : g_0 assign y = w; end endgenerate
endmodule
"""
KID2 = """module kid(input wire ck, input wire [3:0] a, output wire [3:0] y);
 reg [3:0] q; always @(posedge ck) q <= a;
`ifdef DEEP
 reg [3:0] p; always @(posedge ck) p <= q; assign y = p;
`else
 assign y = q;
`endif
endmodule
"""


def run(tmp_path, top=TOP2, kid=KID2, **kw):
    for name, t, k in (("old", TOP, KID), ("new", top, kid)):
        d = tmp_path / name / "rtl"
        d.mkdir(parents=True)
        (d / "top.sv").write_text(t)
        (d / "kid.sv").write_text(k)
    body = E.module_body(tmp_path / "old/rtl/top.sv", "top")
    ref = {"payload_sha256": "p", "rtl_sources": [{"kind": "module", "module": "top", "file": "rtl/top.sv",
                                                   "sha256": hashlib.sha256(body.encode()).hexdigest()}]}
    (tmp_path / "ref.json").write_text(json.dumps(ref))
    args = dict(changed_children=["kid"], kit_define_sets=[["DEEP"]])
    args.update(kw)
    return X.rereceipt(tmp_path / "ref.json", tmp_path / "old", tmp_path / "new", tmp_path / "out.json", **args)


def refused(tmp_path, match, **kw):
    with pytest.raises(X.ReceiptRefused, match=match):
        run(tmp_path, **kw)
    assert not (tmp_path / "out.json").exists() and not (tmp_path / "out.json.rereceipt.json").exists()


def test_changed_child_proven_with_its_parent(tmp_path):
    assert run(tmp_path)["rewritten"] == 1
    p = json.loads((tmp_path / "out.json.rereceipt.json").read_text())["modules"]["top"]
    assert p["children"]["kid"]["old_sha256"] != p["children"]["kid"]["new_sha256"]
    assert int(p["parameter_defaults"][0]["N"], 2) == 0 and p["kit_ports_identical"] == [["DEEP"]]
    assert p["yosys"] and len(p["tool_sha256"]) == 64 and p["define_sets"] == [[]]
    new = json.loads((tmp_path / "out.json").read_text())["rtl_sources"][0]["sha256"]
    assert new == p["new_sha256"] == hashlib.sha256(E.module_body(tmp_path / "new/rtl/top.sv", "top").encode()).hexdigest()


def test_unnamed_changed_child_still_refuses(tmp_path):
    refused(tmp_path, "differs between the trees", changed_children=[])


def test_real_logic_change_in_the_child_refuses(tmp_path):
    refused(tmp_path, "not proven equivalent", kid=KID2.replace("q <= a", "q <= a ^ 4'd1"))


def test_switch_on_in_the_proof_refuses(tmp_path):
    refused(tmp_path, "not proven equivalent", define_sets=[["DEEP"]])


def test_parent_whose_default_is_on_refuses(tmp_path):
    refused(tmp_path, "not proven equivalent", top=TOP2.replace("N=0", "N=1"))


def test_child_without_its_parent_refuses(tmp_path):
    refused(tmp_path, "not proven below a changed receipt module", top=TOP)


def test_child_named_but_unchanged_refuses(tmp_path):
    refused(tmp_path, "not proven below", kid=KID)


def test_kit_defines_are_mandatory(tmp_path):
    refused(tmp_path, "need the define set", kit_define_sets=None)


@pytest.mark.parametrize("a, b", [("[3:0] y);\n wire [3:0] w", "[4:0] y);\n wire [3:0] w"),   # width
                                  ("[3:0] y);\n wire [3:0] w", "[0:3] y);\n wire [3:0] w"),   # bit order
                                  ("[3:0] y);\n wire [3:0] w", "[3:0] y, output wire z);\n wire [3:0] w")])   # one port more
def test_ports_that_change_with_the_kit_switch_refuse(tmp_path, a, b):
    on = TOP2.replace(a, b)
    assert on != TOP2
    refused(tmp_path, "ports differ with the kit defines", top="`ifdef DEEP\n" + on + "`else\n" + TOP2 + "`endif\n")


def test_unfinished_proof_refuses(tmp_path, monkeypatch):
    import subprocess
    real = subprocess.run

    def slow(cmd, *a, **k):
        if str(cmd[-1]).endswith("eq.ys"):
            raise subprocess.TimeoutExpired(cmd, 1)
        return real(cmd, *a, **k)
    monkeypatch.setattr(subprocess, "run", slow)
    refused(tmp_path, "failed to start/finish")


def test_child_moved_to_another_file_refuses(tmp_path):
    real = X._child_source

    def moved(tree, module, near):
        return X.Path("rtl/other.sv") if X.Path(tree).name == "new" else real(tree, module, near)
    X._child_source, keep = moved, real
    try:
        refused(tmp_path, "another file")
    finally:
        X._child_source = keep
