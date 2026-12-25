import json
import shutil
import hashlib

import pytest

import bind_elab as E
import split_lane_reference_export as X

YOSYS = X._yosys()
pytestmark = pytest.mark.skipif(not (shutil.which(YOSYS) or shutil.os.path.exists(YOSYS)), reason="yosys not installed")

OLD = "module m(input wire clk, input wire [7:0] d, output wire [7:0] q); assign q = d; endmodule\n"
STAGED = ("module m(input wire clk, input wire [7:0] d, output reg [7:0] q);\n"
          " always @(posedge clk) q <= d; endmodule\n")
WIDER = STAGED.replace("input wire [7:0] d", "input wire [8:0] d")


def trees(tmp_path, new_text):
    for name, text in (("old", OLD), ("new", new_text)):
        (tmp_path / name / "rtl").mkdir(parents=True)
        (tmp_path / name / "rtl/m.sv").write_text(text)
    body = E.module_body(tmp_path / "old/rtl/m.sv", "m")
    ref = {"payload_sha256": "p", "rtl_sources": [{"kind": "module", "module": "m", "file": "rtl/m.sv",
                                                   "sha256": hashlib.sha256(body.encode()).hexdigest()}]}
    (tmp_path / "ref.json").write_text(json.dumps(ref))
    return tmp_path / "ref.json", tmp_path / "old", tmp_path / "new", tmp_path / "out.json"


def test_staged_change_refuses_without_the_flag_and_passes_with_it(tmp_path):
    args = trees(tmp_path, STAGED)
    with pytest.raises(X.ReceiptRefused):
        X.rereceipt(*args)
    assert X.rereceipt(*args, interface_modules=["m"])["rewritten"] == 1
    proof = json.loads((tmp_path / "out.json.rereceipt.json").read_text())
    assert proof["modules"]["m"]["proof"] == X.INTERFACE


def test_interface_change_refuses(tmp_path):
    args = trees(tmp_path, WIDER)
    with pytest.raises(X.ReceiptRefused, match="interface differs"):
        X.rereceipt(*args, interface_modules=["m"])
    assert not (tmp_path / "out.json").exists()


def test_unused_interface_module_refuses(tmp_path):
    args = trees(tmp_path, STAGED)
    with pytest.raises(X.ReceiptRefused):
        X.rereceipt(*args, interface_modules=["m", "other"])
