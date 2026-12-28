"""KEEP-LIST 12-26: registers the binder writes into the bound module stay separate through synthesis (leaf t5_r2: 768 of 771 flops of a lane were merged)"""
import json
import subprocess
import sys
from pathlib import Path

import pytest

import bound_reg_keep as B
import gen_phys as G

HERE = Path(__file__).resolve().parent
R = "    always @(posedge clk) {n} <= {d};"
SRC = """module s81p_t_bound (input wire clk, input wire rst_n, input wire [3:0] a, input wire [3:0] b, output wire [7:0] y);
    wire [3:0] w_same;
    assign w_same = a[3:0];
    reg [3:0] g_u_g_ln_6_u_cst_hi_gd_s_0_u_src_00aa_q;
    always @(posedge clk) g_u_g_ln_6_u_cst_hi_gd_s_0_u_src_00aa_q <= a;
    (* keep = 1 *) reg [3:0] g_u_g_ln_5_u_cst_hi_gd_s_0_u_src_00aa_q;
    always @(posedge clk) g_u_g_ln_5_u_cst_hi_gd_s_0_u_src_00aa_q <= a;
    reg [3:0] g_u_driver_wl_d_q;
    always @(posedge clk) g_u_driver_wl_d_q <= a & b;
    reg [3:0] g_u_copy_a_q;
    always @(posedge clk) g_u_copy_a_q <= {b[3:1], a[0]};
    reg [3:0] g_u_copy_b_q;
    always @(posedge clk) g_u_copy_b_q <= {a[3:1], w_same[0]};
    reg [3:0] g_u_next_a_q;
    always @(posedge clk) g_u_next_a_q <= g_u_copy_a_q;
    reg [3:0] g_u_next_b_q;
    always @(posedge clk) g_u_next_b_q <= g_u_copy_b_q;
    reg [3:0] g_u_reset_q;
    always @(posedge clk)
        if (!rst_n) g_u_reset_q <= 4'b0000; else g_u_reset_q <= {b[3:1], a[0]};
    reg [3:0] g_u_async_a_q;
    always @(posedge clk or negedge rst_n)
        if (!rst_n) g_u_async_a_q <= 4'b0000; else g_u_async_a_q <= {b[3:1], a[0]};
    reg [3:0] g_u_async_b_q;
    always @(posedge clk or negedge rst_n)
        if (!rst_n) g_u_async_b_q <= 4'b0000; else g_u_async_b_q <= {b[3:1], a[0]};
    reg [3:0] g_u_async_unread_q;
    always @(posedge clk or negedge rst_n)
        if (!rst_n) g_u_async_unread_q <= 4'b0000; else g_u_async_unread_q <= {b[3:1], a[0]};
    reg [3:0] g_u_lone_q;
    always @(posedge clk) g_u_lone_q <= {a[3] ^ b[0], a[2] ^ b[1], a[1] ^ b[2], a[0] ^ b[3]};
    reg [3:0] g_u_unread_gd_s_1_u_q;
    always @(posedge clk) g_u_unread_gd_s_1_u_q <= a;  // file.sv:1.1
    wire [3:0] w_unread;
    assign w_unread = g_u_unread_gd_s_1_u_q;
    reg [3:0] g_u_dead_gd_s_1_u_q;
    always @(posedge clk) g_u_dead_gd_s_1_u_q <= a;
    reg [3:0] g_u_dead_gd_s_2_u_q;
    always @(posedge clk) g_u_dead_gd_s_2_u_q <= g_u_dead_gd_s_1_u_q;
    reg [3:0] g_u_const_gd_s_1_u_q;
    always @(posedge clk) g_u_const_gd_s_1_u_q <= 4'b0110;
    ot_dp_dly #(.W(4), .D(2)) u_d1_x (.clk(clk), .d(a), .q());
    assign y = g_u_g_ln_6_u_cst_hi_gd_s_0_u_src_00aa_q ^ g_u_g_ln_5_u_cst_hi_gd_s_0_u_src_00aa_q ^ g_u_driver_wl_d_q ^ g_u_next_a_q ^ g_u_next_b_q ^ g_u_lone_q ^ g_u_const_gd_s_1_u_q ^ g_u_reset_q ^ g_u_async_a_q ^ g_u_async_b_q;
endmodule
"""
STAGE = "g_u_g_ln_6_u_cst_hi_gd_s_0_u_src_00aa_q"
WANT = {STAGE, "g_u_g_ln_5_u_cst_hi_gd_s_0_u_src_00aa_q", "g_u_driver_wl_d_q", "g_u_copy_a_q", "g_u_copy_b_q", "g_u_next_a_q", "g_u_next_b_q", "g_u_async_a_q", "g_u_async_b_q"}
CELL = "module ot_x (input wire clk, output reg q,\n    output reg wl_d\n);\nendmodule\nmodule ot_bare (output reg [1:0] real_q); endmodule\n"
CFG = "export OT_KEEP_WIRES = ot_x:wl_d ot_absent:q\n"


def kit(tmp, src=SRC, cfg=CFG):
    k = tmp / "gen" / "t"
    (k / "rtl").mkdir(parents=True)
    (k / "rtl" / "s81p_t_bound.sv").write_text(src)
    (k / "rtl" / "bind_cells.sv").write_text(CELL)
    (k / "config.mk").write_text(cfg)
    return k


def test_rule():
    """stage, entry and equal data (through a wire, a part of the bits, and behind equal stages); not: unread (also behind an unread stage), constant, other reset, no twin"""
    assert set(B.select(B.Bound(SRC), ["ot_x:wl_d"])) == WANT
    assert "g_u_driver_wl_d_q" not in B.select(B.Bound(SRC), [])


def test_check_fails_apply_marks_and_a_second_run_changes_nothing(tmp_path, capsys):
    k = kit(tmp_path)
    f = k / "rtl" / "s81p_t_bound.sv"
    assert B.main(["check", str(k)]) == 1 and f"FAIL not marked: {STAGE}" in capsys.readouterr().out
    assert B.main(["apply", str(k)]) == 0
    out = capsys.readouterr().out
    assert "8 newly marked" in out and "NOTE keep entry of a module that is not in the sources: ot_absent:q" in out
    new = f.read_text()
    assert new.replace(B.KEEP, "") == SRC.replace(B.KEEP, "") and new.count(B.KEEP) == 9
    assert (k / "bound_before_reg_keep.txt").read_text() == SRC
    rec = (k / "bound_reg_keep.json").read_bytes()
    assert set(json.loads(rec)["added"]) == WANT - {"g_u_g_ln_5_u_cst_hi_gd_s_0_u_src_00aa_q"}
    assert B.main(["apply", str(k)]) == 0 and f.read_text() == new and (k / "bound_reg_keep.json").read_bytes() == rec


@pytest.mark.parametrize("entry,rc,word", [("ot_x:gone", 0, "WARN"), ("ot_bare:gone", 1, "FAIL"), ("ot_absent:gone", 0, "NOTE")])
def test_entry_without_a_register(tmp_path, capsys, entry, rc, word):
    """module absent = note; module there with another protected register = warning; module there and nothing of it protected = fail"""
    k = kit(tmp_path, cfg=CFG + f"export OT_KEEP_WIRES += {entry}\n")
    assert B.main(["apply", str(k)]) == rc
    assert any(l.startswith("BOUND-REG-KEEP " + word) and entry in l for l in capsys.readouterr().out.splitlines())


def test_an_entry_of_the_bound_module_counts_as_marked(tmp_path):
    k = kit(tmp_path)
    names = B.keep_names(k / "rtl", ["ot_x:wl_d"])
    assert set(names) == {"s81p_t_bound:" + n for n in WANT - {"g_u_g_ln_5_u_cst_hi_gd_s_0_u_src_00aa_q"}}
    (k / "config.mk").write_text(CFG + "export OT_KEEP_WIRES += " + " ".join(names) + "\n")
    assert B.main(["check", str(k)]) == 0
    assert B.keep_names(k / "rtl", ["ot_x:wl_d"] + names) == []


def test_generator_adds_them(tmp_path, monkeypatch):
    k = kit(tmp_path)
    monkeypatch.delenv("OT_BOUND_KEEP", raising=False)
    assert "s81p_t_bound:" + STAGE in G.replica_keep_wires(k / "rtl")
    monkeypatch.setenv("OT_BOUND_KEEP", "0")
    assert "s81p_t_bound:" + STAGE not in G.replica_keep_wires(k / "rtl")
    (k / "rtl" / "s81p_t_bound.sv").unlink()
    assert B.keep_names(k / "rtl", []) == []


def net(short=(), tied=()):
    out = ["module x ();", "  TIELOx1_ASAP7_75t_R _1_ (", "    .L(_z_)", "  );"]
    for n in sorted(WANT):
        for i in range(4):
            if (n, i) in tied:
                out += ["  BUFx2_ASAP7_75t_R _b%d_ (" % len(out), "    .A(_z_),", f"    .Y(\\u_bound.{n}[{i}] )", "  );"]
            elif n not in short:
                out.append(f"  DFFHQNx1_ASAP7_75t_R \\u_bound.{n}[{i}]$_DFF_P_  (")
    return "\n".join(out) + "\nendmodule\n"


@pytest.mark.parametrize("short,tied,line", [((), (), False), ((), [("g_u_copy_a_q", 2)], False), ((STAGE,), (), True)])
def test_line_after_synthesis(tmp_path, short, tied, line):
    """merged stages give one advisory line; a bit tied to a constant is no lost copy; never an exit code"""
    k = kit(tmp_path)
    (tmp_path / "n.v").write_text(net(short, tied))
    r = subprocess.run([sys.executable, "-I", str(HERE / "kit_advisory.py"), str(k), "--netlist", str(tmp_path / "n.v")], capture_output=True, text=True)
    assert r.returncode == 0
    assert (f"1 of 9 that must stay separate are short by 4 flops, e.g. {STAGE} declared 4 flops 0" in r.stdout) == line
    assert line or "bound register" not in r.stdout
    assert B.main(["netlist", str(k), str(tmp_path / "n.v")]) == int(line)


def test_the_check_goes_into_the_kit():
    assert '"tap_group_sinks_check.py", "bound_reg_keep.py")' in (HERE / "gen_phys.py").read_text()


def test_what_the_flops_became(tmp_path, capsys):
    """a net carried by another register's flop is named; a register nobody reads is not counted; --all prints every name"""
    k = kit(tmp_path)
    t = net(("g_u_copy_a_q", STAGE)).replace("endmodule\n", "").replace("\\u_bound.g_u_copy_b_q[1]$_DFF_P_  (", "\\u_bound.g_u_copy_b_q[1]$_DFF_P_  (\n    .QN(_n1_)\n  );")
    t += "  INVx1_ASAP7_75t_R _i1_ (\n    .A(_n1_),\n    .Y(\\u_bound.g_u_copy_a_q[1] )\n  );\nendmodule\n"
    (tmp_path / "n.v").write_text(t)
    assert B.main(["netlist", str(k), str(tmp_path / "n.v"), "--all"]) == 1
    out = capsys.readouterr().out
    assert "SHORT g_u_copy_a_q declared 4 flops 0: " in out and "into u_bound.g_u_copy_b_q[1]" in out
    assert f"SHORT {STAGE} declared 4 flops 0: 4 merged into g_u_g_ln_5_u_cst_hi_gd_s_0_u_src_00aa_q" in out
    assert "unread" not in out and "dead" not in out and "const" not in out
    assert "2 of these short by 8 flops" in out and "4 registers without a reader are not counted" in out


@pytest.mark.parametrize("flops_behind,rc", [(2, 0), (1, 1)])
def test_a_flop_under_a_wire_name_counts_once(tmp_path, capsys, flops_behind, rc):
    """yosys names a flop after a consumer's wire: it is still this register's flop, but two registers behind ONE such flop are merged"""
    a, b = "g_u_async_a_q", "g_u_async_b_q"
    t = net((a, b)).replace("endmodule\n", "")
    for i in range(4):
        for k, n in enumerate((a, b)):
            q = f"_q{i}_{k if flops_behind == 2 else 0}_"
            if k < flops_behind:
                t += f"  DFFHQNx1_ASAP7_75t_R \\u_bound.w_alias{k}_{i}$_DFF_P_  (\n    .QN({q})\n  );\n"
            t += f"  INVx1_ASAP7_75t_R _i{i}{k}_ (\n    .A({q}),\n    .Y(\\u_bound.{n}[{i}] )\n  );\n"
    (tmp_path / "n.v").write_text(t + "endmodule\n")
    assert B.main(["netlist", str(kit(tmp_path)), str(tmp_path / "n.v")]) == rc
    assert ("1 of these short by 4 flops" in capsys.readouterr().out) == bool(rc)
