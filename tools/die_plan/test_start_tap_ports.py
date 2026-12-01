"""G0 START tap ports (C-START-TAP-PORT-MISSING): missing-port fixture fails, clean control passes."""
import gzip
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check as C
import start_tap_ports as T


def _stages(tmp, ids, gz=False):
    doc = dict(schema="ot_start_stages/1", stages=[dict(id=i, region=f"st:{i}", clock_port=f"t_st_{i}__clk") for i in ids])
    p = tmp / ("start_stages.json.gz" if gz else "start_stages.json")
    (gzip.open(p, "wt") if gz else open(p, "w")).write(json.dumps(doc))
    return p


def _ctree(tmp, ports, name="ctree.v"):
    p = tmp / name
    p.write_text("// c\nmodule die_ctree (root, " + ", ".join(ports) + ");\n  input root;\n"
                 + "".join(f"  output {x};\n" for x in ports) + "endmodule\n")
    return p


def test_missing_port_is_blocking_error_naming_stage_and_port(tmp_path):
    ss = _stages(tmp_path, ["b0", "r1_1", "r2_1"])
    ct = _ctree(tmp_path, ["t_sp3__clk", "t_st_b0__clk"])
    R = C.Report()
    rec = T.check({}, R, start_stages=str(ss), die_ctree=str(ct))
    errs = R.errors()
    assert len(errs) == 2 and rec["missing_count"] == 2 and rec["required"] == 3
    assert all(e["check"] == "start_tap_ports" for e in errs)
    assert "t_st_r1_1__clk" in errs[0]["msg"] and "r1_1" in errs[0]["msg"] and "START stage" in errs[0]["msg"]


def test_clean_control_passes(tmp_path):
    ss = _stages(tmp_path, ["b0", "r1_1"], gz=True)
    ct = _ctree(tmp_path, ["t_st_b0__clk", "t_st_r1_1__clk", "t_sp3__clk"])
    R = C.Report()
    rec = T.check({}, R, start_stages=str(ss), die_ctree=str(ct))
    assert R.items == [] and rec["missing_count"] == 0 and rec["required"] == 2


def test_many_missing_are_counted_not_flooded(tmp_path):
    ss = _stages(tmp_path, [f"x{i}" for i in range(50)])
    ct = _ctree(tmp_path, ["t_sp3__clk"])
    R = C.Report()
    T.check({}, R, start_stages=str(ss), die_ctree=str(ct), max_msgs=5)
    assert len(R.errors()) == 6 and "45 more" in R.errors()[-1]["msg"]


def test_no_ctree_is_warn_not_silent(tmp_path):
    ss = _stages(tmp_path, ["b0"])
    R = C.Report()
    T.check({}, R, start_stages=str(ss))
    assert not R.errors() and len(R.items) == 1 and R.items[0]["level"] == "WARN" and "UNVERIFIED" in R.items[0]["msg"]


def test_plan_provider_nodes_and_plandir_autodiscovery(tmp_path):
    raw = dict(clock=dict(landing_network=dict(start_tree=dict(provider=dict(nodes=[dict(id="b0", clock_port="t_st_b0__clk")])))))
    _ctree(tmp_path, ["t_sp3__clk"])
    R = C.Report()
    T.check(raw, R, plan_dir=str(tmp_path))      # PLANDIR/ctree.v found
    assert len(R.errors()) == 1
    d = tmp_path / "NF" / "plan"
    d.mkdir(parents=True)
    pv = tmp_path / "NF" / "provider_e1"
    pv.mkdir()
    _stages(pv, ["b0"], gz=True)
    _ctree(d, ["t_st_b0__clk"])
    R2 = C.Report()
    rec = T.check({}, R2, plan_dir=str(d))
    assert R2.items == [] and rec["required"] == 1


def test_no_start_stages_no_error_but_unverified_warn(tmp_path):
    # flow review 1447: no stage list found -> one WARN (UNVERIFIED), no ERROR; an explicit empty list stays silent
    R = C.Report()
    rec = T.check({}, R, plan_dir=str(tmp_path))
    assert rec["required"] == 0 and not R.errors()
    assert [i["level"] for i in R.items] == ["WARN"] and "UNVERIFIED" in R.items[0]["msg"]


def test_recorded_unreadable_ctree_fails_not_warns(tmp_path):
    ss = _stages(tmp_path, ["b0"])
    R = C.Report()
    T.check({}, R, start_stages=str(ss), die_ctree=str(tmp_path / "gone.v"))
    assert len(R.errors()) == 1 and "cannot be read" in R.errors()[0]["msg"]
    bad = tmp_path / "bad.v"
    bad.write_text("not verilog")
    R2 = C.Report()
    T.check({}, R2, start_stages=str(ss), die_ctree=str(bad))
    assert len(R2.errors()) == 1


def test_publish_gate_forwards_die_ctree_to_g0():
    src = (Path(__file__).resolve().parents[1] / "autopilot" / "publish_gate.py").read_text()
    assert src.count("die_ctree") >= 8 and "\"--die-ctree\"" in src and "marker.get(\"die_ctree\")" in src



def test_no_stage_source_warns_not_silent(tmp_path):
    """flow review 1447: KV printed required=0 without a WARN; with no stage list at all, 0 is UNVERIFIED (WARN), never a pass"""
    import os
    import start_tap_ports as STP

    class _R:
        def __init__(self):
            self.w, self.e = [], []

        def warn(self, c, m):
            self.w.append(m)

        def err(self, c, m):
            self.e.append(m)
    old = {k: os.environ.pop(k, None) for k in ("OT_START_STAGES", "OT_DIE_CTREE")}
    try:
        r = _R()
        rec = STP.check({"partition_types": {}}, r, plan_dir=str(tmp_path))
        assert rec["required"] == 0 and rec.get("unverified") and not r.e
        assert len(r.w) == 1 and "UNVERIFIED" in r.w[0]
        # an explicit, empty stage list is a real measurement of 0: no WARN
        (tmp_path / "start_stages.json").write_text('{"stages": []}')
        r2 = _R()
        rec2 = STP.check({"partition_types": {}}, r2, plan_dir=str(tmp_path))
        assert rec2["required"] == 0 and not r2.w and not r2.e
    finally:
        for k, v in old.items():
            if v is not None:
                os.environ[k] = v
