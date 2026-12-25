"""lec_flop_class_scan.py: positive-only netlist OK; DFFLQN with a falling-edge clock in the RTL OK; DFFLQN without
one SUSPICIOUS; unreachable netlist / RTL UNREACHABLE.  Mutants are in test_mutants."""
import json
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import lec_flop_class_scan as s  # noqa: E402


def _netlist(tmp, cells):
    lines = ["module t(clk, a);", "  input clk, a;"]
    for i, c in enumerate(cells):
        lines.append(f"  {c}_ASAP7_75t_R \\r{i}$_DFF_P_ (.CLK(clk), .D(a));")
    lines += ["endmodule", ""]
    p = tmp / "n.v"
    p.write_text("\n".join(lines))
    return str(p)


def _kit(tmp, rtl):
    (tmp / "rtl").mkdir(exist_ok=True)
    (tmp / "rtl" / "t.sv").write_text(rtl)
    (tmp / "config.mk").write_text("export DESIGN_NAME = t\nexport VERILOG_FILES = /work/rtl/t.sv\n")
    return str(tmp)


POS = ["DFFHQNx1", "DFFHQNx2", "DFFASRHQNx1", "SDFHx1", "DFFHQx4"]
RTL_POS = "module t(input clk, input rn, input d, output reg q);\n always @(posedge clk or negedge rn) if (!rn) q<=0; else q<=d;\nendmodule\n"
RTL_NEG = "module t(input clk, input d, output reg q);\n always @(negedge clk) q<=d;\nendmodule\n"


def test_classes():
    assert [s.classify_cell(t) for t in ("DFFHQNx1", "DFFASRHQNx1", "SDFHx1", "DFFLQNx1", "SDFLx2", "DLLx1", "DHLx3",
                                          "ICGx1", "DFFQ")] == ["pos", "pos", "pos", "neg", "neg", "latch", "latch",
                                                                "other", "other"]


def test_positive_only_is_ok_even_with_reset_negedge(tmp_path):
    r = s.scan_one(_netlist(tmp_path, POS), _kit(tmp_path, RTL_POS))
    assert (r["pos"], r["neg"], r["verdict"]) == (5, 0, "OK") and r["rtl_negedge_clk"] == 0, r


def test_negedge_flops_with_rtl_negedge_ok(tmp_path):
    r = s.scan_one(_netlist(tmp_path, POS + ["DFFLQNx1", "DFFLQNx2"]), _kit(tmp_path, RTL_NEG))
    assert r["neg"] == 2 and r["rtl_negedge_clk"] == 1 and r["verdict"] == "OK", r


def test_negedge_flops_without_rtl_cause_are_suspicious(tmp_path):
    r = s.scan_one(_netlist(tmp_path, POS + ["DFFLQNx1"]), _kit(tmp_path, RTL_POS))
    assert r["neg"] == 1 and r["rtl_negedge_clk"] == 0 and r["verdict"] == "SUSPICIOUS", r


def test_rtl_comment_and_reset_negedge_are_no_cause(tmp_path):
    rtl = "// always @(negedge clk) q <= d;\n/* @(negedge clk) */\nmodule t; always @(posedge clk or negedge rst_n) ; always @(posedge c or negedge arst) ; endmodule\n"
    r = s.scan_one(_netlist(tmp_path, ["DFFLQNx1"]), _kit(tmp_path, rtl))
    assert r["verdict"] == "SUSPICIOUS" and r["rtl_negedge_clk"] == 0, r


def test_direct_dfflqn_instance_in_rtl_is_a_cause(tmp_path):
    rtl = "module t; DFFLQNx1_ASAP7_75t_R u (.CLK(clk), .D(d), .QN(q)); endmodule\n"
    assert s.scan_one(_netlist(tmp_path, ["DFFLQNx1"]), _kit(tmp_path, rtl))["verdict"] == "OK"


def test_unreachable(tmp_path):
    assert s.scan_one(str(tmp_path / "nope.v"))["verdict"] == "UNREACHABLE"
    n = _netlist(tmp_path, ["DFFLQNx1"])
    assert s.scan_one(n, None)["verdict"] == "UNREACHABLE"                  # negedge flop, RTL not given
    (tmp_path / "config.mk").write_text("export VERILOG_FILES = /work/rtl/gone.sv\n")
    assert s.scan_one(n, str(tmp_path))["verdict"] == "UNREACHABLE"          # RTL file missing
    assert s.scan_one(_netlist(tmp_path, POS), None)["verdict"] == "OK"      # no negedge flop: RTL not needed


def test_latches_counted_and_rtl_latch_use(tmp_path):
    r = s.scan_one(_netlist(tmp_path, ["DLLx1", "DHLx1", "DFFHQNx1"]),
                   _kit(tmp_path, "module t; always_latch if (!clk) q = d; endmodule\n"))
    assert r["latch"] == 2 and r["rtl_latch"] == 1 and r["verdict"] == "OK", r


def test_units_table_resolves_work_paths_and_checks_sha(tmp_path, capsys):
    kit = tmp_path / "kit"
    (kit / "run").mkdir(parents=True)
    nl = kit / "run" / "6_final.v"
    nl.write_text("  DFFLQNx1_ASAP7_75t_R \\a (.CLK(c));\n")
    _kit(kit, RTL_POS)
    import hashlib
    (kit / "lec").mkdir()
    (kit / "lec" / "lec.json").write_text(json.dumps(dict(netlist="/work/run/6_final.v", verdict="EQUIVALENT",
                                                          netlist_sha256=hashlib.sha256(nl.read_bytes()).hexdigest())))
    u = tmp_path / "u.tsv"
    u.write_text(f"unitA\t{kit}/signoff/signoff.json\t{kit}/lec/lec.json\n")
    assert s.main([str(u)]) == 1
    row = dict(zip(s.COLUMNS, capsys.readouterr().out.splitlines()[1].split("\t")))
    assert row["verdict"] == "SUSPICIOUS" and row["sha_check"] == "match" and row["lec_verdict"] == "EQUIVALENT", row
    assert row["neg"] == "1" and row["unit"] == "unitA"
    (kit / "lec" / "lec.json").write_text(json.dumps(dict(netlist="/work/run/6_final.v", netlist_sha256="0" * 64)))
    s.main([str(u)])
    assert "MISMATCH" in capsys.readouterr().out
    u.write_text(f"unitC\t-\t{tmp_path}/none/lec.json\t{nl}\t{kit}\n")        # explicit netlist + kit (archived record)
    s.main([str(u)])
    row = dict(zip(s.COLUMNS, capsys.readouterr().out.splitlines()[1].split("\t")))
    assert row["verdict"] == "SUSPICIOUS" and row["neg"] == "1" and row["rtl_negedge_clk"] == "0", row   # RTL_POS: no falling clock
    u.write_text(f"unitB\t-\t{tmp_path}/none/lec.json\n")
    s.main([str(u)])
    assert "UNREACHABLE" in capsys.readouterr().out


@pytest.mark.parametrize("name,old,new,test", [
    ("neg_class", 'return "pos" if m.group(1) == "H" else "neg"', 'return "pos"', "test_negedge_flops_without_rtl_cause_are_suspicious"),
    ("suspicious", 'return "SUSPICIOUS"', 'return "OK"', "test_negedge_flops_without_rtl_cause_are_suspicious"),
    ("reset_is_clock", "if not RESETLIKE.search(n) and (CLOCKLIKE.search(n) or not has_pos))", "if True)", "test_rtl_comment_and_reset_negedge_are_no_cause"),
    ("async_rn_is_clock", "(CLOCKLIKE.search(n) or not has_pos)", "True", "test_positive_only_is_ok_even_with_reset_negedge"),
    ("comments", 't = COMMENT.sub(" ", text)', "t = text", "test_rtl_comment_and_reset_negedge_are_no_cause"),
    ("unreach", 'if not rtl_known:', 'if False:', "test_unreachable"),
])
def test_mutants(tmp_path, name, old, new, test):
    """break the condition in a copy of the tool and watch the named test go red (a guard that stays green proves nothing)"""
    import subprocess
    src = (HERE / "lec_flop_class_scan.py").read_text()
    assert src.count(old) == 1, name
    d = tmp_path / "m"
    d.mkdir()
    (d / "lec_flop_class_scan.py").write_text(src.replace(old, new))
    (d / "test_lec_flop_class_scan.py").write_text((HERE / "test_lec_flop_class_scan.py").read_text())
    r = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", "-x",
                        f"{d}/test_lec_flop_class_scan.py::{test}"], capture_output=True, text=True, cwd=d)
    assert r.returncode != 0, (name, r.stdout[-400:])
