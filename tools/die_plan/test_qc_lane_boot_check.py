"""qc_lane_boot_check: the counts are those of slice E0 of bind 8, the table is the one the slice bench runs with."""
import copy
import hashlib
import json
from pathlib import Path

import pytest
import qc_lane_boot_check as C

LAND = b"landing"
SHA = hashlib.sha256(LAND).hexdigest()
HI = dict(command=26, request=28, answer=27, answer_added=0, wrom_request=28, wrom_answer=26, wrom_answer_added=0)
LO = dict(command=21, request=16, answer=23, answer_added=4, wrom_request=28, wrom_answer=21, wrom_answer_added=5)


def src(head=C.NEW, ids=range(8), odd=None):
    t = ""
    for k in range(8):
        h = C.OLD if k == odd else head
        t += (f"module qfd_qc_su_lane_w_l{k} (input wire clk);\n  {h} #(.MEMORY_ALIGNMENT(3)"
              + (f", .LANE_ID({list(ids)[k]})" if h == C.NEW else "") + f") u_u_head{k} (.clk(clk));\nendmodule\n")
    return [("top.sv", t)]


def data():
    landed = dict(landing_sha256=SHA, slices=dict(E0=[dict(HI if k < 4 else LO, lane=k) for k in range(8)]))
    rows = [dict(lane=k, wait=60 if k < 4 else 65, req_pad=0 if k < 4 else 17, wrom_pad=2) for k in range(8)]
    table = dict(landing_sha256=SHA, slices=dict(E0=rows))
    return landed, table, dict(slices=dict(E0=[hex(w) for w in C.start_program(rows)] + ["0x1"]))


def test_good_case_is_proven():
    assert C.check(src(), SHA, *data()) == ("PROVEN", [], [])


def test_old_cores_are_named_and_no_core_fails():
    assert C.check(src(C.OLD))[0] == "NOT_APPLICABLE_OLD_CORES"
    assert C.check([("x.sv", "module a; endmodule")])[0] == "FAIL"


def _mut(rule, f, s=None, sha=SHA):
    d = [copy.deepcopy(x) for x in data()]
    f(*d)
    v, bad, _ = C.check(s or src(), sha, *d)
    assert v == "FAIL" and bad and all(b.startswith(rule) for b in bad), (v, bad)


def _set(q, i, key, val):
    def f(landed, table, program):
        x = (landed if q == "l" else table)["slices"]["E0"][i]
        if val is None:
            del x[key]
        else:
            x[key] = val
        if q == "t" and val is not None:
            program["slices"]["E0"] = C.start_program(table["slices"]["E0"])   # program follows the table: only the die disagrees
    return f


def nop(*_):
    pass


@pytest.mark.parametrize("rule,f,s,sha", [
    ("rule 1", nop, src(odd=3), SHA), ("rule 6", nop, src(ids=[0, 2, 1, 3, 4, 5, 6, 7]), SHA), ("rule 2", nop, None, "0" * 64),
    ("rule 2", _set("t", 5, "wait", None), None, SHA), ("rule 2", _set("t", 0, "wrom_pad", None), None, SHA),
    ("rule 2", _set("l", 2, "wrom_answer", None), None, SHA), ("rule 4", _set("t", 5, "wait", 64), None, SHA),
    ("rule 7", _set("t", 0, "wrom_pad", 1), None, SHA), ("rule 7", _set("l", 6, "wrom_answer_added", 6), None, SHA)])
def test_red_controls(rule, f, s, sha):
    _mut(rule, f, s, sha)


def test_one_answer_stage_more_on_the_die_is_found():
    d = data()
    d[0]["slices"]["E0"][5]["answer_added"] = 5
    v, bad, _ = C.check(src(), SHA, *d)
    assert v == "FAIL" and any(b.startswith("rule 4: E0 lane 5: wait 65, the die needs 66") for b in bad)


def test_padding_and_wait_wrong_together_is_found():
    d = data()
    d[1]["slices"]["E0"][5].update(wait=66, req_pad=18)           # self consistent, but the lane asks the memory one clock late
    d[2]["slices"]["E0"] = C.start_program(d[1]["slices"]["E0"])
    v, bad, _ = C.check(src(), SHA, *d)
    assert v == "FAIL" and any("request reaches the memory" in b for b in bad)


def test_range():
    d = data()
    d[1]["slices"]["E0"][7]["req_pad"] = 61
    assert any(b.startswith("rule 3") for b in C.check(src(), SHA, *d)[1])


@pytest.mark.parametrize("i", range(5))
def test_each_start_instruction_is_compared(i):
    d = data()
    d[2]["slices"]["E0"][i] = "0x0"
    assert C.check(src(), SHA, *d)[1] == [f"rule 5: E0: su instruction {i} is not the start program built from the boot table"]


def test_program_missing_stops_and_trial_is_marked(tmp_path):
    landed, table, program = data()
    (tmp_path / "top.sv").write_text(src()[0][1])
    (tmp_path / "land").write_bytes(LAND)
    for n, x in (("landed", landed), ("table", table), ("program", program)):
        (tmp_path / n).write_text(json.dumps(x))
    base = ["--src", str(tmp_path / "top.sv"), "--landing", str(tmp_path / "land"), "--landed", str(tmp_path / "landed"),
            "--table", str(tmp_path / "table"), "--out", str(tmp_path / "o.json")]
    assert C.main(base) == 1
    assert C.main(base + ["--trial-no-program"]) == 3 and "DO_NOT_COUNT" in json.loads((tmp_path / "o.json").read_text())
    assert C.main(base + ["--program", str(tmp_path / "program")]) == 0
    table["slices"]["E0"][5]["wait"] = 64
    (tmp_path / "table").write_text(json.dumps(table))
    assert C.main(base + ["--trial-no-program"]) == 1               # the trial switch opens rule 5 only


def test_stage_counts_of_another_landing_are_refused():
    for sha in ("0" * 64, None):
        d = data()
        d[0]["landing_sha256"] = sha
        assert C.check(src(), SHA, *d)[1] == [f"rule 2: stage counts taken from landing {sha}, the bind uses {SHA}"]


def test_a_wait_that_is_too_long_is_refused():
    d = data()
    d[1]["slices"]["E0"][5]["wait"] = 66
    d[2]["slices"]["E0"] = C.start_program(d[1]["slices"]["E0"])
    assert C.check(src(), SHA, *d)[1] == ["rule 4: E0 lane 5: wait 66, the die needs 65"]


@pytest.mark.parametrize("q", [0, 1])
def test_a_slice_in_only_one_file_is_refused(q):
    d = data()
    d[q]["slices"]["W0"] = d[q]["slices"]["E0"]
    assert any(b.startswith("rule 2: slices differ") for b in C.check(src(), SHA, *d)[1])


def test_a_head_outside_the_lane_cores_is_refused():
    s = src() + [("other.sv", f"module mine (input wire clk);\n  {C.NEW} #(.LANE_ID(0)) u_h (.clk(clk));\nendmodule\n")]
    assert C.check(s, SHA, *data())[1] == [f"rule 1: head outside a lane core: other.sv: {C.NEW} in module mine"]


# ---------------------------------------------------------------- the bind's call
def _files(tmp_path, d=None, head=C.NEW):
    (tmp_path / "top.sv").write_text(src(head)[0][1])
    (tmp_path / "land").write_bytes(LAND)
    for n, x in zip(("landed", "table", "program"), d or data()):
        (tmp_path / n).write_text(json.dumps(x))
    return [tmp_path / "top.sv"], {"lane_boot": {"landed": "landed", "table": "table", "program": "program"}}, tmp_path, tmp_path / "land"


def test_gate_says_nothing_without_new_cores(tmp_path):
    f, _ab, base, land = _files(tmp_path, head=C.OLD)
    assert C.bind_gate(f, {}, base, land) == ([], None)


def test_gate_stops_new_cores_without_the_plan_key(tmp_path):
    f, ab, base, land = _files(tmp_path)
    errs, rec = C.bind_gate(f, {}, base, land)
    assert rec["verdict"] == "FAIL" and "does not name" in errs[0]
    errs, rec = C.bind_gate(f, ab, base, land)
    assert errs == [] and rec["verdict"] == "PROVEN" and set(rec["files_sha256"]) == {"landed", "table", "program"}


def _views(tmp_path, monkeypatch, new):
    """eight hard core entries; view files of the lanes in `new` are unknown, the others are the known old ones"""
    out = []
    for k in range(8):
        f = tmp_path / f"l{k}.lef"
        f.write_text(f"MACRO old{k}")
        monkeypatch.setattr(C, "OLD_LEF_SHA256", set(C.OLD_LEF_SHA256) | {hashlib.sha256(f.read_bytes()).hexdigest()})
        if k in new:
            f.write_text(f"MACRO new{k}")
        out.append({"module": f"qfd_qc_su_lane_w_l{k}", "inst": f"u_lane{k}", "lef": f.name})
    return out


def test_gate_tells_old_from_new_by_the_core_view(tmp_path, monkeypatch):
    f, ab, base, land = _files(tmp_path)
    ab["lane_boot"]["rtl"] = ["top.sv"]
    assert C.bind_gate([], {}, base, land, _views(tmp_path, monkeypatch, ())) == ([], None)
    assert "does not name" in C.bind_gate([], {}, base, land, _views(tmp_path, monkeypatch, range(8)))[0][0]
    errs, rec = C.bind_gate([], ab, base, land, _views(tmp_path, monkeypatch, range(8)))
    assert errs == [] and rec["verdict"] == "PROVEN" and len(rec["new_views"]) == 8
    errs, rec = C.bind_gate([], ab, base, land, _views(tmp_path, monkeypatch, [2]))
    assert rec["verdict"] == "FAIL" and "mixed" in errs[0]
    v = _views(tmp_path, monkeypatch, range(8))
    (tmp_path / "l4.lef").unlink()
    assert "old or new core unknown" in C.bind_gate([], ab, base, land, v)[0][0]


def test_the_known_views_are_the_ones_in_the_tree():
    d = Path(C.HERE).parents[1] / "physical/die_plan/qwen_compute/qcviews_1111/views"
    if not d.is_dir():
        pytest.skip("views not in this checkout")
    assert {hashlib.sha256((d / f"qfd_qc_su_lane_w_l{k}/qfd_qc_su_lane_w_l{k}.lef").read_bytes()).hexdigest() for k in range(8)} == C.OLD_LEF_SHA256


def test_gate_missing_program_and_missing_file(tmp_path):
    f, ab, base, land = _files(tmp_path)
    del ab["lane_boot"]["program"]
    assert C.bind_gate(f, ab, base, land)[1]["verdict"] == "FAIL"
    errs, rec = C.bind_gate(f, ab, base, land, trial=True)
    assert errs == [] and rec["verdict"] == "TRIAL" and "DO_NOT_COUNT" in rec
    ab["lane_boot"]["table"] = "gone"
    assert C.bind_gate(f, ab, base, land, trial=True)[1]["verdict"] == "FAIL"


def test_a_real_bind_calls_the_gate(tmp_path, monkeypatch, capsys):
    T = pytest.importorskip("test_bind_pad_tail_split")
    if not getattr(T, "YOSYS", True):
        pytest.skip("no yosys")
    monkeypatch.setenv("OT_HCPARAM_ALL", "0")
    p = T._plan(tmp_path, None)
    assert T._bind(p, tmp_path / "a", "elab", "bind") == 0 and "QC_LANE_BOOT" not in "".join(capsys.readouterr())
    s = tmp_path / "src" / "spar.sv"
    s.write_text(s.read_text() + f"\nmodule {C.NEW} #(parameter LANE_ID=0)(input wire clk); endmodule\n"
                 + "".join(f"module qfd_qc_su_lane_w_l{k}(input wire clk); {C.NEW} #(.LANE_ID({k})) u_h(.clk(clk)); endmodule\n" for k in range(8)))
    import bind
    out = tmp_path / "b"
    assert T._bind(p, out, "elab") == 0
    assert bind.main(["bind", str(p), "--out", str(out), "--strict"]) != 0          # counting binds run with --strict
    assert "asbuilt.lane_boot does not name" in json.dumps(json.loads((out / "bind_errors_all.json").read_text()))
