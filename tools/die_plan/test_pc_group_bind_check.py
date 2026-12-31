"""PC-GROUP-LD: a bind refuses a kv3_pc type whose four cores are not in step with the one landing calendar (pc_group_bind_check.py)."""
import ast
import hashlib
import json
import os
import shutil
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent / "qwen_kv_die")]
import pc_group_bind_check as C  # noqa: E402

PC = "kv3_pc_x"


def src(tmp_path, ldx=None, grp='qkd_g', edit=None):
    """asbuilt_sources.json of a small bind: wrapper -> group module -> landing calendar"""
    p = '' if ldx is None else f', .LDX({ldx})'
    t = (f'module qkd_kvs_grp_r2c (input wire ck);\n  qkd_kvs_grp u_core (.ck(ck));\nendmodule\n'
         f'module qkd_kvs_grp (input wire ck);\n  qkd_kv_landing_cal #(.SAME_CLOCK(1), .MUT(0){p}) u_lcal (.ck(ck));\nendmodule\n')
    if edit:
        assert t.count(edit[0]) == 1, edit
        t = t.replace(*edit)
    f = tmp_path / 'grp.sv'
    f.write_text(t)
    j = tmp_path / 'asbuilt_sources.json'
    j.write_text(json.dumps(dict(full=[], lib=[str(f)], sha256={str(f): hashlib.sha256(f.read_bytes()).hexdigest()})))
    return str(j)


def sv(go=(3, 3, 3, 3), back=(3, 3, 3, 3), edit=None, pcf='qkd_kvs_pcf'):
    t = 'module kv3_pc_x (input wire clk);\n'
    slg, body = [], ''
    for q in range(4):
        t += f'wire [3:0] op{q}_slg; wire [3:0] ip{q}_slg; wire [1:0] oc{q}_grp; wire [1:0] of{q}_grp;\n'
        slg += [f'.o_pc{q}(op{q}_slg)', f'.i_pc{q}(ip{q}_slg)']
        t += f'wire [3:0] ig{q}_grp; wire [3:0] og{q}_grp;\n'
        body += (f'ot_dp_dly #(.W(4), .D({go[q]})) u_g{q} (.clk(clk), .d(op{q}_slg), .q(ig{q}_grp));\n' if go[q] else f'assign ig{q}_grp = op{q}_slg;\n')
        body += f'assign og{q}_grp = {{of{q}_grp, oc{q}_grp}};\n'
        body += (f'ot_dp_dly #(.W(4), .D({back[q]})) u_b{q} (.clk(clk), .d(og{q}_grp), .q(ip{q}_slg));\n' if back[q] else f'assign ip{q}_slg = og{q}_grp;\n')
        body += f'qkd_c kvpc{q} (.i_grp_c(ig{q}_grp[1:0]), .o_grp_c(oc{q}_grp));\n{pcf} kvpc{q}_f (.i_grp_f(ig{q}_grp[3:2]), .o_grp_f(of{q}_grp));\n'
    t += f'qkd_kvs_grp_r2c slg ({", ".join(slg)});\n' + body + 'endmodule\n'
    if edit:
        assert t.count(edit[0]) == 1, edit
        t = t.replace(*edit)
    return t


def run(tmp_path, ldx=1, env=None, emitted=None, name=PC, text=None, **k):
    f = tmp_path / f"{name}.sv"
    f.write_text(text if text is not None else sv(**k))
    src(tmp_path, ldx)
    return C.bind_check(tmp_path, [tmp_path / "bind_cells.sv", f], emitted or {name}, str(tmp_path), environ={C.ENV: env} if env else {})


def test_equal_cores_pass(tmp_path):
    r = run(tmp_path)
    assert r["refuse"] and r["errors"] == [] and r["failed"] == 0 and r["checked"] == 1
    assert r["types"][PC]["go"] == r["types"][PC]["back"] == [3] * 4
    assert json.loads((tmp_path / "bind_pc_group.json").read_text())["failed"] == 0


@pytest.mark.parametrize("k,ldx,want", [
    (dict(go=(3, 3, 2, 3)), 1, "go stages differ"),
    (dict(back=(3, 3, 3, 4)), 1, "back stages differ"),
    (dict(go=(2, 3, 3, 3), back=(4, 3, 3, 3)), 1, "go stages differ"),            # equal sums are not enough
    (dict(), 0, "LD 10 (core 4 + go + back) is above the range 8"),
    (dict(), None, "above the range 8"),
    (dict(go=(6,) * 4, back=(7,) * 4), 1, "LD 17 (core 4 + go + back) is above the range 16"),
    (dict(pcf="qkd_kvs_unknown"), 1, "not readable"),
    (dict(edit=(".i_grp_f(ig2_grp[3:2])", ".i_grp_f(2'b00)")), 1, "not readable"),
])
def test_refused(tmp_path, k, ldx, want):
    r = run(tmp_path, ldx, **k)
    assert r["failed"] == 1 and any(want in e for e in r["errors"]), r
    assert all(e.startswith(f"{C.CODE} {PC}: ") for e in r["errors"])


@pytest.mark.parametrize("go,back,ldx", [((2,) * 4, (2,) * 4, 0), ((6,) * 4, (6,) * 4, 1)])
def test_range_ends_pass(tmp_path, go, back, ldx):
    assert run(tmp_path, ldx, go=go, back=back)["errors"] == []


def test_parts_of_one_core_differ(tmp_path):
    t = sv()
    a = "ot_dp_dly #(.W(4), .D(3)) u_g1 (.clk(clk), .d(op1_slg), .q(ig1_grp));"
    assert t.count(a) == 1
    t = t.replace(a, a.replace(".W(4)", ".W(2)").replace("op1_slg", "op1_slg[1:0]").replace("ig1_grp", "ig1_grp[1:0]")
                  + "\n" + a.replace(".W(4), .D(3)", ".W(2), .D(2)").replace("u_g1", "u_g1f").replace("op1_slg", "op1_slg[3:2]").replace("ig1_grp", "ig1_grp[3:2]"))
    r = run(tmp_path, text=t)
    assert any("parts c and f differ" in e for e in r["errors"]), r


def test_missing_file_or_sources_fail(tmp_path):
    src(tmp_path, 1)
    assert "no bound RTL file" in C.bind_check(tmp_path, [], {PC}, "", environ={})["errors"][0]
    (tmp_path / "asbuilt_sources.json").unlink()
    assert "not readable" in run_without_sources(tmp_path)["errors"][0]


def run_without_sources(tmp_path):
    f = tmp_path / f"{PC}.sv"
    f.write_text(sv())
    return C.bind_check(tmp_path, [f], {PC}, "", environ={})


def test_other_types_are_not_touched(tmp_path):
    assert run(tmp_path, name="kv3_hg_a", text="module kv3_hg_a (input wire a);\nendmodule\n") is None
    assert not (tmp_path / "bind_pc_group.json").exists()
    assert run(tmp_path, name="renamed", go=(3, 3, 3, 2))["failed"] == 1           # found by its group module


def test_mode(tmp_path):
    bad = dict(go=(1, 3, 3, 3))
    mixed = {PC, "kv3_hg_a"}
    r = run(tmp_path, emitted=mixed, **bad)
    assert r["errors"] == [] and r["failed"] == 1 and any("REPORT ONLY" in x for x in r["lines"])
    assert run(tmp_path, emitted=mixed, env="gate", **bad)["errors"]
    assert run(tmp_path, emitted=mixed, env="typo", **bad)["errors"]
    assert run(tmp_path, env="warn", **bad)["errors"] == []
    r = run(tmp_path, env="off", **bad)
    assert r["errors"] == [] and "OFF" in r["lines"][0]


def test_paths_of_a_copied_tree(tmp_path):
    (tmp_path / "rtl").mkdir()
    j = Path(src(tmp_path, 1))
    d = json.loads(j.read_text())
    old = d["lib"][0]
    (tmp_path / "rtl/grp.sv").write_bytes(Path(old).read_bytes())
    gone = "/no/such/tree/rtl/grp.sv"
    j.write_text(json.dumps(dict(full=[], lib=[gone], sha256={gone: d["sha256"][old]})))
    f = tmp_path / f"{PC}.sv"
    f.write_text(sv())
    assert C.bind_check(tmp_path, [f], {PC}, str(tmp_path), environ={})["errors"] == []
    (tmp_path / "rtl/grp.sv").write_text("module x (input wire a);\nendmodule\n")
    assert "changed since the bind" in C.bind_check(tmp_path, [f], {PC}, str(tmp_path), environ={})["errors"][0]


def test_bind_calls_it_before_scope_split_and_report():
    """the call sits in cmd_bind, its errors reach B.errors before the scope split, the attribution and the report"""
    text = (HERE / "bind.py").read_text()
    fn = next(n for n in ast.parse(text).body if isinstance(n, ast.FunctionDef) and n.name == "cmd_bind")
    body = ast.get_source_segment(text, fn)
    at = [body.index(x) for x in ("pc_group_bind_check.bind_check(", 'B.errors.extend(_pcg["errors"])', "= probe_scope_split(", "= attribute_errors(B.errors, set(B.by_type), _path_types(B), _module_types(B),\n                                                getattr")]
    assert at == sorted(at)


def test_bind_attributes_the_error_to_its_type():
    import bind
    errs = [f"{C.CODE} {PC}: go stages differ over the four cores: [1, 3, 3, 3]"]
    assert bind.attribute_errors(errs, {PC, "kv3_hg_a"}, {}) == ({PC: errs}, [])


@pytest.mark.skipif(not (os.environ.get("OT_BIND_YOSYS") or shutil.which("docker")), reason="no Yosys (OT_BIND_YOSYS) and no docker")
def test_real_bind_refuses_only_the_named_type(tmp_path, monkeypatch):
    """the real strict bind of examples/bind_tiny, with a finding put on one of its types"""
    import bind
    shutil.copytree(HERE / "examples" / "bind_tiny", tmp_path / "src")
    plan = json.loads((tmp_path / "src/die_plan.json").read_text())
    plan["asbuilt"]["base"] = str(tmp_path / "src")
    pf, out = tmp_path / "plan.json", tmp_path / "out"
    pf.write_text(json.dumps(plan))
    monkeypatch.delenv("OT_BIND_ONLY_TYPES", raising=False)
    monkeypatch.delenv(C.ENV, raising=False)
    assert bind.main(["elab", str(pf), "--out", str(out), "--mem", "4"]) == 0

    def strict():
        rc = bind.main(["bind", str(pf), "--out", str(out), "--mem", "4", "--strict"])
        return rc, json.loads((out / "bind_report.json").read_text())
    rc, rep = strict()
    assert rc == 0 and rep["n_errors"] == 0 and "pc_group" not in rep               # no pc type: nothing changes
    typ = sorted(rep["types"])[0]
    seen = []

    def fake(o, files, emitted, base, modules=None, extra=()):
        seen.append((set(emitted), all(Path(f).is_file() for f in files)))
        return {typ: dict(findings=["go stages differ over the four cores: [1, 3, 3, 3]"])}
    monkeypatch.setattr(C, "check", fake)
    rc, rep = strict()
    assert rc == 0 and rep["n_errors"] == 0 and rep["pc_group"]["failed"] == 1      # mixed bind, default: report only
    assert seen == [(set(rep["types"]), True)]
    monkeypatch.setenv(C.ENV, "gate")
    rc, rep = strict()
    assert rc == 1 and rep["errors"] == [f"{C.CODE} {typ}: go stages differ over the four cores: [1, 3, 3, 3]"]
    assert set(rep["type_receipt"]["refused"]) == {typ} and rep["type_receipt"]["n_unattributed"] == 0


def test_type_whose_module_name_differs(tmp_path, monkeypatch):
    """bind writes <module>.sv: the file is found by module name, and a renamed kv3_pc module is not skipped (review of #1267)"""
    f = tmp_path / "kv3_pc_v3_part.sv"
    f.write_text("module kv3_pc_v3_part; endmodule\n")
    seen = C.check(tmp_path, [str(f)], ["kv3_pc_v3"], tmp_path, {"kv3_pc_v3": "kv3_pc_v3_part"})
    assert "no bound RTL file of this type" not in seen["kv3_pc_v3"]["findings"]
    g = tmp_path / "x_part.sv"
    g.write_text("  qkd_kvs_grp u ();\n")
    assert list(C.check(tmp_path, [str(g)], ["ren"], tmp_path, {"ren": "x_part"})) == ["ren"]
    assert C.check(tmp_path, [str(g)], ["ren"], tmp_path) == {}


def test_substituted_group_module_is_read_from_the_bind_added_files(tmp_path):
    """substitute_inst puts the variant's file in the bind's own list, not in the elaboration's"""
    f = tmp_path / f"{PC}.sv"
    f.write_text(sv(edit=("qkd_kvs_grp_r2c slg", "qkd_kvs_grp_r2c_l2 slg")))
    src(tmp_path, 1)
    v = tmp_path / "grp_l2.sv"
    v.write_text("module qkd_kvs_grp_r2c_l2 (input wire ck);\n  qkd_kvs_grp_l2 u_core (.ck(ck));\nendmodule\n"
                 "module qkd_kvs_grp_l2 (input wire ck);\n  qkd_kv_landing_cal #(.LDX(2)) u_lcal (.ck(ck));\nendmodule\n")
    kw = dict(emitted={PC}, base=str(tmp_path), environ={})
    control = C.bind_check(tmp_path, [f], **kw)
    assert control["failed"] == 1 and "no landing calendar" in control["errors"][0]
    r = C.bind_check(tmp_path, [f], extra=[str(v)], **kw)
    assert r["errors"] == [] and r["types"][PC]["ld_max"] == 32
