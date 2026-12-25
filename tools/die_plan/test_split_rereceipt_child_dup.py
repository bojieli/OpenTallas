"""C-RERECEIPT-CHILDDUP: a child with a simulation stub and a byte-identical copy resolves to one source; two bodies refuse."""
import pytest
import split_lane_reference_export as X


def _write(root, rel, body):
    p = root / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(body)


def test_stub_and_copy_resolve(tmp_path):
    body = "module kid(input a, output y);\n  assign y = a;\nendmodule\n"
    _write(tmp_path, "rtl/a/lib.sv", body)
    _write(tmp_path, "rtl/b/lib.sv", body)
    _write(tmp_path, "rtl/test/sim.sv", body.replace("= a", "= ~a"))
    assert str(X._child_source(tmp_path, "kid", "rtl/none")) == "rtl/a/lib.sv"


def test_two_bodies_refuse(tmp_path):
    body = "module kid(input a, output y);\n  assign y = a;\nendmodule\n"
    _write(tmp_path, "rtl/a/lib.sv", body)
    _write(tmp_path, "rtl/b/lib.sv", body.replace("= a", "= ~a"))
    with pytest.raises(X.ReceiptRefused):
        X._child_source(tmp_path, "kid", "rtl/none")
