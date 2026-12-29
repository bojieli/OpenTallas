"""ELAB-FRESH 12-25 (COORD, PVSO): a bind does not take a die netlist elaborated from other sources or settings; the last tests run the real elaboration and binder"""
import hashlib
import json
import os
import shutil
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import bind as BD  # noqa: E402
import bind_elab as E  # noqa: E402
import elab_fresh as F  # noqa: E402
import svc_arrival_check as SAC  # noqa: E402
import test_bind as TB  # noqa: E402


@pytest.fixture(autouse=True)
def own_environment():
    before = dict(os.environ)
    yield
    os.environ.clear()
    os.environ.update(before)


def tree(tmp_path, name="tree"):
    d = tmp_path / name
    shutil.copytree(TB.EX, d)
    return d, dict(json.loads((d / "die_plan_lanes.json").read_text())["asbuilt"], defines=["A=1", "B"])


def record(out, ab, base, old=False):
    """OUT as an elaboration of this tree leaves it, without running Yosys"""
    out.mkdir(exist_ok=True)
    tops, full, lib, _ = E.plan_sources(dict(ab, netlist=E.stage_netlists(ab, base, out)), base, None, shim_dir=out)
    rec = dict(base=str(base), sha256=E._source_shas(tops + full + lib), hard_params=dict(files=[], masters={}), settings=E.elab_settings(ab, base),
               includes=E.include_files(tops + full + lib)[0])
    if old:
        del rec["settings"], rec["includes"]
        (out / "asbuilt.ys").write_text(E.yosys_script(ab, tops, full, lib, out / "asbuilt.json"))
    (out / "asbuilt_sources.json").write_text(json.dumps(rec))
    return rec


@pytest.mark.parametrize("old", [False, True])
def test_the_same_tree_passes_also_from_another_folder(tmp_path, old):
    d, ab = tree(tmp_path)
    record(tmp_path / "o", ab, d, old)
    d2, _ = tree(tmp_path, "copy")
    shutil.rmtree(d)
    r = F.check_record(tmp_path / "o", ab, d2)
    assert not r["stop"] and not r["report"] and r["sources"] == 3           # an older record of sources that include nothing needs no included files
    assert r["checked"] == (["sources", "settings"] if old else ["sources", "includes", "settings"])


@pytest.mark.parametrize("f", ["leaves.sv", "par.sv", "die.v"])
def test_a_changed_source_stops_wherever_the_record_points(tmp_path, f):
    d, ab = tree(tmp_path)
    record(tmp_path / "o", ab, d)
    d2, _ = tree(tmp_path, "copy")
    (d2 / f).write_text((d2 / f).read_text() + "// new\n")
    r = F.check_record(tmp_path / "o", ab, d2)                # the tree of the record is still there and unchanged
    assert len(r["stop"]) == 1 and f"source {f}: elaborated" in r["stop"][0]
    assert hashlib.sha256((d2 / f).read_bytes()).hexdigest()[:12] in r["stop"][0]


def including(tmp_path):
    """leaves.sv includes h.svh from its own folder, h.svh includes deep.svh from the folder of another source"""
    d, ab = tree(tmp_path)
    (d / "sub").mkdir()
    shutil.move(d / "par.sv", d / "sub/par.sv")
    s = (d / "leaves.sv").read_text()
    (d / "leaves.sv").write_text('`include "h.svh"\n`ifdef NEVER\n`include "nowhere.svh"\n`endif\n// `include "comment.svh"\n' + s)
    (d / "h.svh").write_text('`define W 1\n`include "deep.svh"\n')
    (d / "sub/deep.svh").write_text("`define DEEP 1\n")
    return d, dict(ab, files=["leaves.sv", "sub/par.sv"])


@pytest.mark.parametrize("f", ["h.svh", "sub/deep.svh"])
def test_a_changed_included_file_stops(tmp_path, f):
    d, ab = including(tmp_path)
    record(tmp_path / "o", ab, d)
    assert F.check_record(tmp_path / "o", ab, d)["stop"] == []
    assert E.include_files([d / "leaves.sv", d / "sub/par.sv"])[1] == ["nowhere.svh"]
    (d / f).write_text((d / f).read_text().replace(" 1", " 2"))
    r = F.check_record(tmp_path / "o", ab, d)
    assert len(r["stop"]) == 1 and f"included file {Path(f).name}: elaborated" in r["stop"][0] and hashlib.sha256((d / f).read_bytes()).hexdigest()[:12] in r["stop"][0]


def test_an_older_record_says_that_included_files_are_not_checked(tmp_path):
    d, ab = including(tmp_path)
    record(tmp_path / "o", ab, d, old=True)
    (d / "h.svh").write_text("`define W 2\n")
    r = F.check_record(tmp_path / "o", ab, d)
    assert not r["stop"] and len(r["report"]) == 1 and "included files NOT CHECKED" in r["report"][0] and "h.svh" in r["report"][0] and "includes" not in r["checked"]
    F.finish(tmp_path / "o", r, False)
    assert json.loads((tmp_path / "o" / F.RECORD).read_text())["verdict"] == "NOT CHECKED"


def test_a_file_the_elaboration_never_saw_stops(tmp_path):
    d, ab = tree(tmp_path)
    record(tmp_path / "o", ab, d)
    (d / "leaves2.sv").write_text((d / "leaves.sv").read_text() + "// other\n")
    r = F.check_record(tmp_path / "o", dict(ab, files=["leaves2.sv", "par.sv"]), d)
    assert any("leaves2.sv: elaborated without it" in x for x in r["stop"]) and any("leaves.sv" in x and "does not read it" in x for x in r["stop"])


@pytest.mark.parametrize("old", [False, True])
@pytest.mark.parametrize("change, says", [(dict(defines=["A=2", "B"]), "A=2"), (dict(defines=["A=1", "B", "OT_NEW"]), "OT_NEW"), (dict(defines=["B"]), "A=1"),
                                          (dict(dissolve=[]), "keep"), (dict(collect_memories=True), "collect_memories")])
def test_other_settings_stop(tmp_path, change, says, old):
    d, ab = tree(tmp_path)
    record(tmp_path / "o", ab, d, old)
    r = F.check_record(tmp_path / "o", dict(ab, **change), d)
    assert any(says in x for x in r["stop"]), r


def test_other_hard_parameters_stop(tmp_path):
    d, ab = tree(tmp_path)
    record(tmp_path / "o", ab, d)
    (d / "hp.json").write_text(json.dumps(dict(schema="opentallas.frame_kit.hard_params.v1", masters=dict(lf_a=dict(ID=3)))))
    r = F.check_record(tmp_path / "o", dict(ab, hard_params=["hp.json"]), d)
    assert any("ELAB_OLD hard_params: elaborated" in x for x in r["stop"])
    (d / "hp.json").write_text("{}")
    assert any("cannot be read" in x for x in F.check_record(tmp_path / "o", dict(ab, hard_params=["hp.json"]), d)["stop"])


def test_an_older_record_gives_its_settings_from_the_script(tmp_path):
    d, ab = tree(tmp_path)
    record(tmp_path / "o", dict(ab, collect_memories=True), d, old=True)
    assert not F.check_record(tmp_path / "o", dict(ab, collect_memories=True), d)["stop"]
    assert any("collect_memories" in x for x in F.check_record(tmp_path / "o", ab, d)["stop"])
    (d / "hp.json").write_text(json.dumps(dict(schema="opentallas.frame_kit.hard_params.v1", masters=dict(lf_a=dict(ID=3)))))
    assert any("hard_params" in x for x in F.check_record(tmp_path / "o", dict(ab, collect_memories=True, hard_params=["hp.json"]), d)["stop"])


def test_what_is_not_recorded_is_reported_as_not_checked(tmp_path):
    d, ab = tree(tmp_path)
    o = tmp_path / "o"
    o.mkdir()
    r = F.check_record(o, ab, d)
    assert not r["stop"] and "NOT CHECKED" in r["report"][0] and not r["checked"]
    assert F.finish(o, r, False) == [] and json.loads((o / F.RECORD).read_text())["verdict"] == "NOT CHECKED"
    rec = record(o, ab, d)
    (o / "asbuilt_sources.json").write_text(json.dumps({k: v for k, v in rec.items() if k not in ("sha256", "settings")}))
    r = F.check_record(o, ab, d)
    assert not r["stop"] and len(r["report"]) == 2 and not r["checked"]
    (o / "asbuilt_sources.json").write_text("{")
    assert F.check_record(o, ab, d)["stop"]


def netlist(**extra):
    p = lambda *names: {n: dict(direction="input", bits=[1]) for n in names}      # noqa: E731
    m = {"lf_b": dict(attributes=dict(blackbox="1"), ports=p("clk", "i", "id", "o", "flt")),
         "lf_a$tdie.x": dict(attributes=dict(hdlname="lf_a", blackbox="1"), ports=p("clk", "rst_n", "i", "o")),
         "trep": dict(attributes=dict(blackbox="1"), ports=p("clk", "d", "q"))}
    m.update(extra)
    return dict(modules=m)


def test_ports_of_the_tree_and_of_the_netlist_agree(tmp_path):
    d, ab = tree(tmp_path)
    assert F.ports(netlist(), ab, d) == ([], 2)                        # trep is declared nowhere


def test_a_port_the_elaborated_module_lacks_stops(tmp_path):
    d, ab = tree(tmp_path)
    s = (d / "leaves.sv").read_text()
    (d / "leaves.sv").write_text(s.replace("module lf_b (input wire clk,", "module lf_b (input wire clk,\n`ifdef OT_TH\n input wire [39:0] l_th,\n`endif\n"))
    assert F.ports(netlist(), ab, d)[0] == []                          # the define is off
    got = F.ports(netlist(), dict(ab, defines=["OT_TH"]), d)[0]
    assert len(got) == 1 and "module lf_b" in got[0] and "lacks port(s) l_th" in got[0]
    s2 = s.replace("input wire rst_n, ", "", 1)
    assert s2 != s
    (d / "leaves.sv").write_text(s2)
    assert "module lf_a: the tree does not declare port(s) rst_n" in F.ports(netlist(), ab, d)[0][0]


def test_another_alias_stops(tmp_path):
    """an alias may leave every file as it is (no name of it in the die top): only the setting tells"""
    d, ab = tree(tmp_path)
    record(tmp_path / "o", ab, d)
    r = F.check_record(tmp_path / "o", dict(ab, alias={"no_such_master": "lf_a"}), d)
    assert len(r["stop"]) == 1 and "ELAB_OLD alias" in r["stop"][0]


def test_of_two_declarations_the_one_the_front_end_reads_last_counts(tmp_path, monkeypatch):
    d, ab = tree(tmp_path)
    full = (d / "leaves.sv").read_text()
    (d / "stub.sv").write_text(full.replace("input wire rst_n, ", "", 1))          # lf_a without rst_n
    lists = lambda lib, tops: lambda *a, **k: ([str(d / x) for x in tops], [], [str(d / x) for x in lib], {})      # noqa: E731
    monkeypatch.setattr(E, "plan_sources", lists(["stub.sv"], ["leaves.sv"]))
    assert F.ports(netlist(), ab, d)[0] == []
    monkeypatch.setattr(E, "plan_sources", lists(["leaves.sv"], ["stub.sv"]))
    assert "module lf_a" in F.ports(netlist(), ab, d)[0][0]


def test_a_netlist_with_defines_of_single_types_is_compared_with_them(tmp_path):
    d, ab = tree(tmp_path)
    s = (d / "leaves.sv").read_text()
    (d / "leaves.sv").write_text(s.replace("module lf_b (input wire clk,", "module lf_b (input wire clk,\n`ifdef OT_TYPE\n input wire l_th,\n`endif\n"))
    y = netlist()
    y["modules"]["lf_b"]["ports"]["l_th"] = dict(direction="input", bits=[1])
    out = tmp_path / "o"
    out.mkdir()
    (out / "asbuilt.json").write_text('{"form": "the variant"}')
    assert F.type_defines(out) == [] and "the tree does not declare port(s) l_th" in F.ports(y, ab, d, F.type_defines(out))[0][0]
    rec = dict(added=["OT_TYPE"], asbuilt_sha256=hashlib.sha256(b'{"form": "the variant"}').hexdigest())
    (out / "type_defines.json").write_text(json.dumps(rec))
    assert F.type_defines(out) == ["OT_TYPE"] and F.ports(y, ab, d, F.type_defines(out))[0] == []
    (out / "asbuilt.json").write_text('{"form": "elaborated again without it"}')
    assert F.type_defines(out) == []


def test_a_trial_is_marked_in_the_kit(tmp_path):
    assert F.MARKER == SAC.ELAB_MARKER
    res = dict(stop=["x"], report=[], checked=[], sources=0)
    assert F.finish(tmp_path, res, True) == [] and SAC.bind_do_not_count(tmp_path)["findings"] == ["x"]
    assert F.finish(tmp_path, res, False) == ["x"] and not SAC.bind_do_not_count(tmp_path)


# ---- the real elaboration and binder ----------------------------------------------------------------------------------
@pytest.mark.skipif(not TB.HAVE_YOSYS or not hasattr(hashlib, "file_digest"), reason="needs Yosys and python >= 3.11")
def test_real_bind_of_a_reused_netlist(tmp_path):
    d, _ = tree(tmp_path)
    plan, out = d / "die_plan_lanes.json", tmp_path / "o"
    j = json.loads(plan.read_text())
    j["asbuilt"]["base"] = str(d)
    plan.write_text(json.dumps(j))
    bind = lambda *a: (BD._ELABORATED.clear(), BD.main(["bind", str(plan), "--out", str(out), "--mem", "4", *a]))[1]      # noqa: E731
    fresh = lambda: json.loads((out / F.RECORD).read_text())      # noqa: E731
    assert TB.run(plan, out, "elab") == 0
    assert bind() == 0 and fresh()["verdict"] == "OK" and fresh()["checked"] == ["sources", "includes", "settings", "ports"] and fresh()["modules"] >= 4
    keep = (out / "asbuilt_sources.json").read_text()
    s = (d / "leaves.sv").read_text()
    (d / "leaves.sv").write_text(s + "// changed after the elaboration\n")
    assert bind() != 0
    assert fresh()["verdict"] == "STOP" and TB.report(out)["n_errors"] == 1 and "leaves.sv" in TB.report(out)["errors"][0]
    assert bind("--trial") == 0 and SAC.bind_do_not_count(out) and TB.report(out)["n_errors"] == 0
    # no record: the port check still sees a port the netlist lacks
    (out / "asbuilt_sources.json").unlink()
    (out / "asbuilt.ys").unlink()
    assert bind() == 0 and fresh()["verdict"] == "NOT CHECKED" and fresh()["checked"] == ["ports"]
    (d / "leaves.sv").write_text(s.replace("module lf_b (input wire clk,", "module lf_b (input wire clk, input wire [39:0] l_th,"))
    assert bind() != 0 and "lacks port(s) l_th" in TB.report(out)["errors"][0]
    (d / "leaves.sv").write_text(s)
    (out / "asbuilt_sources.json").write_text(keep)
    assert bind() == 0 and not SAC.bind_do_not_count(out)
