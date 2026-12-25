"""C-RERECEIPT-PARAM: a parameter added or given a new default on purpose must be named; ports stay identical."""
import hashlib
import json

import pytest

import bind_elab as E
import split_lane_reference_export as X

HAVE = X.Path(X._yosys()).is_file()
pytestmark = pytest.mark.skipif(not HAVE, reason="no yosys")

OLD = "module top #(parameter integer A=0)(input wire ck, input wire [3:0] a, output reg [3:0] y);\n always @(posedge ck) y <= a;\nendmodule\n"
NEW = ("module top #(parameter integer A=1, parameter integer B=0)(input wire ck, input wire [3:0] a, output reg [3:0] y);\n"
       " always @(posedge ck) y <= B ? ~a : a;\nendmodule\n")


def run(tmp_path, new=NEW, changes=("A", "B"), interface=("top",), module="top"):
    for name, text in (("old", OLD), ("new", new)):
        (tmp_path / name / "rtl").mkdir(parents=True)
        (tmp_path / name / "rtl/top.sv").write_text(text)
    body = E.module_body(tmp_path / "old/rtl/top.sv", "top")
    (tmp_path / "ref.json").write_text(json.dumps({"payload_sha256": "p", "rtl_sources": [
        {"kind": "module", "module": "top", "file": "rtl/top.sv", "sha256": hashlib.sha256(body.encode()).hexdigest()}]}))
    return X.rereceipt(tmp_path / "ref.json", tmp_path / "old", tmp_path / "new", tmp_path / "out.json",
                       interface_modules=list(interface), parameter_changes={module: list(changes)} if changes else None)


def refused(tmp_path, match, **kw):
    with pytest.raises(X.ReceiptRefused, match=match):
        run(tmp_path, **kw)
    assert not (tmp_path / "out.json").exists()


def test_named_changes_pass_and_are_recorded(tmp_path):
    assert run(tmp_path)["rewritten"] == 1
    got = json.loads((tmp_path / "out.json.rereceipt.json").read_text())["modules"]["top"]["parameter_changes"][0]
    assert sorted(got) == ["A", "B"] and got["B"][0] is None and got["A"][0] != got["A"][1]


def test_unnamed_refuse(tmp_path):
    refused(tmp_path, "interface differs", changes=())


def test_one_not_named_refuses(tmp_path):
    refused(tmp_path, "parameters changed", changes=("B",))


def test_named_but_unchanged_refuses(tmp_path):
    refused(tmp_path, "parameters changed", changes=("A", "B", "C"))


def test_removed_parameter_refuses(tmp_path):
    refused(tmp_path, "removed", new=NEW.replace("parameter integer A=1, ", ""))


def test_port_change_refuses(tmp_path):
    refused(tmp_path, "interface differs", new=NEW.replace("input wire [3:0] a", "input wire [4:0] a"))


def test_only_for_interface_modules(tmp_path):
    refused(tmp_path, "only an interface module", interface=())
