"""odb_flop_class_scan.py: master counts -> classes -> verdict; the Tcl runs in the ORFS image on a tiny synthetic db."""
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import odb_flop_class_scan as o  # noqa: E402

IMAGE = "openroad/orfs:asap7lock"


def _image():
    return bool(shutil.which("docker")) and subprocess.run(["docker", "image", "inspect", IMAGE],
                                                           capture_output=True).returncode == 0


SCAN = ("ODBSCAN\tk1\tDFFHQNx1_ASAP7_75t_R\t10\nODBSCAN\tk1\tDFFASRHQNx1_ASAP7_75t_R\t2\nODBSCAN\tk1\tINVx1_ASAP7_75t_R\t99\n"
        "ODBSCAN\tk2\tDFFHQNx1_ASAP7_75t_R\t5\nODBSCAN\tk2\tDFFLQNx1_ASAP7_75t_L\t3\nODBSCAN\tk2\tDLLx1_ASAP7_75t_R\t1\n"
        "ODBSCAN\tk2\tICGx1_ASAP7_75t_R\t4\nODBERR\tk3\tbad file\n")


def _units(*rows):
    return "".join("\t".join(r) + "\n" for r in rows)


def _rtl(tmp, text, name="u1"):
    d = tmp / "p" / "kits" / f"{name}__1x1" / "rtl"
    d.mkdir(parents=True, exist_ok=True)
    (d / "t.sv").write_text(text)
    return str(tmp)


def test_parse_and_classes():
    counts, errs = o.parse_scan(SCAN)
    assert counts["k1"] == {"DFFHQNx1": 10, "DFFASRHQNx1": 2, "INVx1": 99} and errs == {"k3": "bad file"}
    c = o.classes(counts["k2"])
    assert (c["pos"], c["neg"], c["latch"], c["icg"], c["neg_types"]) == (5, 3, 1, 4, {"DFFLQNx1": 3})
    c = o.classes(counts["k1"])
    assert (c["pos"], c["neg"], c["other"]) == (12, 0, 0)


def test_verdicts(tmp_path):
    u = _units(("k1", "u1", "HEAD", "aa", "match", "/x"), ("k2", "u2", "QC", "bb", "match", "/y"),
               ("k3", "u3", "QC", "cc", "match", "/z"), ("k4", "u4", "QC", "dd", "MISMATCH", "/w"),
               ("k5", "u5", "QC", "ee", "absent", "/v"))
    rows = {r["key"]: r for r in o.report(u, SCAN, None)}
    assert rows["k1"]["verdict"] == "OK" and rows["k2"]["verdict"] == "RTL-UNKNOWN" and rows["k3"]["verdict"] == "UNREADABLE"
    assert rows["k4"]["verdict"] == "SHA-MISMATCH" and rows["k4"]["neg"] == "-" and rows["k5"]["verdict"] == "UNREADABLE"
    repo = _rtl(tmp_path, "module t; always @(posedge clk or negedge rn) ; endmodule\n", "u2")
    assert {r["key"]: r for r in o.report(u, SCAN, repo)}["k2"]["verdict"] == "SUSPICIOUS"      # RTL found, no falling clock
    repo = _rtl(tmp_path, "module t; always @(negedge clk) q<=d; endmodule\n", "u2")
    r = {r["key"]: r for r in o.report(u, SCAN, repo)}["k2"]
    assert r["verdict"] == "OK" and r["rtl_negedge"] == 1


def test_cli_table_and_rc(tmp_path, capsys):
    (tmp_path / "u.tsv").write_text(_units(("k2", "u2", "QC", "bb", "match", "/y")))
    (tmp_path / "s.txt").write_text(SCAN)
    repo = _rtl(tmp_path, "module t; endmodule\n", "u2")
    assert o.main(["report", "--units", str(tmp_path / "u.tsv"), "--scan", str(tmp_path / "s.txt"), "--repo", repo]) == 1
    assert "SUSPICIOUS" in capsys.readouterr().out
    assert o.main(["tcl"]) == 0 and "odb::read_db" in capsys.readouterr().out


@pytest.mark.skipif(not _image(), reason="needs docker + the ORFS image (openroad)")
def test_tcl_counts_a_tiny_synthetic_db(tmp_path):
    P = "/OpenROAD-flow-scripts/flow/platforms/asap7"
    (tmp_path / "t.v").write_text("module t(input clk, input d, output q, output q2);\n"
                                  "  wire a, b, c;\n"
                                  "  DFFHQNx1_ASAP7_75t_R f1 (.CLK(clk), .D(d), .QN(a));\n"
                                  "  DFFLQNx1_ASAP7_75t_R f2 (.CLK(clk), .D(a), .QN(b));\n"
                                  "  DFFLQNx1_ASAP7_75t_R f3 (.CLK(clk), .D(b), .QN(c));\n"
                                  "  DLLx1_ASAP7_75t_R l1 (.CLK(clk), .D(c), .Q(q));\n  assign q2 = c;\nendmodule\n")
    (tmp_path / "mk.tcl").write_text(
        f"read_lef {P}/lef/asap7_tech_1x_201209.lef\nread_lef {P}/lef/asap7sc7p5t_28_R_1x_220121a.lef\n"
        f"read_lef {P}/lef/asap7sc7p5t_28_L_1x_220121a.lef\nread_verilog /w/t.v\nlink_design t\nwrite_db /w/t.odb\nexit\n")
    (tmp_path / "scan.tcl").write_text(o.TCL)
    (tmp_path / "list.tsv").write_text("k1\t/w/t.odb\nk2\t/w/missing.odb\n")
    sh = "openroad -no_splash -exit /w/mk.tcl && ODB_LIST=/w/list.tsv openroad -no_splash -exit /w/scan.tcl"
    r = subprocess.run(["docker", "run", "--rm", "-v", f"{tmp_path}:/w", IMAGE, "bash", "-lc",
                        "source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; " + sh], capture_output=True, text=True,
                       timeout=300)
    counts, errs = o.parse_scan(r.stdout)
    assert counts.get("k1") == {"DFFHQNx1": 1, "DFFLQNx1": 2, "DLLx1": 1}, (r.stdout[-800:], r.stderr[-400:])
    assert "k2" in errs and o.classes(counts["k1"])["neg"] == 2
    assert o.parse_names(r.stdout) == {"k1": ["f2", "f3"]}, r.stdout[-400:]


LK = ["u_bound.u_cland_x_i/u_ring.dch[3].sd_c[1]$_DFFE_NP_", "u_a.u_lk_nk_r0_p/q", "u_rst_in/cap_f$_DFF_N_",
      "x.u_rrl_3/q$_DFF_N_", "u_w/u_ring.ctl_lap[0]$_DFFE_NP_", "u_cland_origin/sf$_DFF_N_"]
LOOKALIKE = ["u_ring_buf_cnt_reg$_DFF_N_", "lockup_state_reg$_DFF_N_", "ft_hop_cnt_reg$_DFF_N_", "foo_negedge_cap_reg$_DFF_N_",
             "res_n_sync_reg$_DFF_N_", "negrls_data$_DFF_N_", "core/u_rst_in_x/cap_f$_DFF_N_", "u_foo/u_ring.x$_DFF_N_"]


def test_name_groups_and_verdict():
    cnt, ex = o.group_names(LK)
    assert cnt == {"clock-landing-ring": 3, "lockup": 1, "reset-entry-negedge": 1, "negrl-relay": 1}
    assert o.name_verdict(cnt) == "DESIGNED-NAMED"
    cl, _ = o.group_names(LOOKALIKE)
    assert cl == {"other": len(LOOKALIKE)} and o.name_verdict(cl) == "UNNAMED"
    assert o.name_verdict(o.group_names(LK + LOOKALIKE[:1])[0]) == "MIXED"
    cnt, ex = o.group_names(LK + ["core/u_x/foo_reg$_DFF_N_"] * 7)
    assert cnt["other"] == 7 and ex["other"] == ["core/u_x/foo_reg$_DFF_N_"] * 5 and len(ex["lockup"]) == 1 and len(ex["clock-landing-ring"]) == 3
    assert o.name_verdict(cnt) == "MIXED"
    assert o.name_verdict({"other": 3}) == "UNNAMED" and o.name_verdict({}) == "-"
    assert o.parse_names("ODBNEG\tk\ta\nODBSCAN\tk\tDFFLQNx1\t1\nODBNEG\tk\tb\nODBNEG\tj\tc\n") == {"k": ["a", "b"], "j": ["c"]}


@pytest.mark.parametrize("old,new,test", [
    ('"DESIGNED-NAMED" if other == 0 else', '"DESIGNED-NAMED" if True else', "test_name_groups_and_verdict"),
    ('("UNNAMED" if other == n else "MIXED")', '"MIXED"', "test_name_groups_and_verdict"),
    ('next((g for g, rx in NAME_GROUPS if rx.search(n)), "other")', '"other"', "test_name_groups_and_verdict"),
    (r'r"^" + _TOP + r"(?:u_cland_\w+/|u_w/u_ring\.)"', 'r"zzz"', "test_name_groups_and_verdict"),
    (r'r"^" + _TOP + r"(?:u_cland_\w+/|u_w/u_ring\.)"', 'r"u_ring"', "test_name_groups_and_verdict"),
    (r'r"(?:^|[./])(?:u_lk_nk_|u_fl_)\w+(?:[/.]|\$|$)"', 'r"lockup|u_lk_|u_fl_"', "test_name_groups_and_verdict"),
    (r'r"(?:^|[./])(?:u_lk_nk_|u_fl_)\w+(?:[/.]|\$|$)"', 'r"zzz"', "test_name_groups_and_verdict"),
    (r'r"(?:^|[./])u_rrl_\w+/(?:q|state)(?:\$|$)"', 'r"negrl"', "test_name_groups_and_verdict"),
    (r'r"(?:^|[./])u_rrl_\w+/(?:q|state)(?:\$|$)"', 'r"zzz"', "test_name_groups_and_verdict"),
    (r'r"^" + _TOP + r"u_(?:rst|run)_in/cap_f(?:\$|$)"', 'r"u_rst_in|cap_f"', "test_name_groups_and_verdict"),
    (r'r"^" + _TOP + r"u_(?:rst|run)_in/cap_f(?:\$|$)"', 'r"zzz"', "test_name_groups_and_verdict"),
    ("if len(ex.setdefault(g, [])) < 5:", "if True:", "test_name_groups_and_verdict"),
    ('if f[0] == "ODBNEG" and len(f) >= 3:', "if False:", "test_name_groups_and_verdict"),
    ("DFFL|SDFL|DFFASRL", "DFFLX", "test_tcl_counts_a_tiny_synthetic_db"),
    ('if m.startswith("ICG"):', 'if False:', "test_parse_and_classes"),
    ("if rtl[1] > 0:", "if True:", "test_verdicts"),
    ('if shachk != "match":', 'if False:', "test_verdicts"),
    ("if rtl is None:", "if False:", "test_verdicts"),
    ("if c[\"neg\"] == 0:", "if False:", "test_verdicts"),
])
def test_mutants(tmp_path, old, new, test):
    src = (HERE / "odb_flop_class_scan.py").read_text()
    assert src.count(old) == 1, old
    d = tmp_path / "m"
    d.mkdir()
    (d / "odb_flop_class_scan.py").write_text(src.replace(old, new))
    (d / "lec_flop_class_scan.py").write_text((HERE / "lec_flop_class_scan.py").read_text())
    (d / "test_odb_flop_class_scan.py").write_text((HERE / "test_odb_flop_class_scan.py").read_text())
    r = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", "-x",
                        f"{d}/test_odb_flop_class_scan.py::{test}"], capture_output=True, text=True, cwd=d)
    assert r.returncode != 0, (old, r.stdout[-300:])
