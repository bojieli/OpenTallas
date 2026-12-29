"""plan key transport_keep_relays: every relay_depth stage keeps its own flop (S81 T29), the kit RTL step run for real"""
import json
import re
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import bind
import kit_transport_keep as K
import schema
import test_bind as TB

LINE = "    ot_dp_dly #(.W(4), .D(1)) u_y_xd_snk_d_k0_0 (.clk(clk), .d(a), .q(b));\n    ot_dp_dly #(.W(4), .D(1)) u_d1_other (.clk(clk), .d(a), .q(c));\n"


def plan(key, relay=True):
    return {"transport_keep_relays": key, "partition_types": {"t": {"relay_depth": [{"inst": "snk"}]} if relay else {}}}


@pytest.mark.parametrize("p,hit", [(plan(True), 1), (plan(None), 0), (plan(False), 0), (plan(True, relay=False), 0), (plan({"except": ["t"]}), 0),
                                   (plan({"except": ["u"]}), 1)])
def test_which_types(p, hit):
    out, rep = K.apply(LINE, None, auto=K.relay_rows(p, "t"))
    assert (out == LINE and rep is None) if not hit else (rep["instances"] == ["u_y_xd_snk_d_k0_0"] and "ot_dp_dly #(.W(4), .D(1)) u_d1_other" in out)


def test_joins_a_list_and_only_the_list_must_match():
    out, rep = K.apply(LINE, ["u_d1_other"], auto=[K.RELAY_STAGES])
    assert rep["instances"] == ["u_d1_other", "u_y_xd_snk_d_k0_0"]
    assert K.apply(out, ["u_d1_other"], auto=[K.RELAY_STAGES])[0] == out
    assert K.apply(LINE.splitlines(True)[1], None, auto=[K.RELAY_STAGES])[0] == LINE.splitlines(True)[1] + "\n" + K.TS.KEEP_CELL
    with pytest.raises(K.TransportKeepError):
        K.apply(LINE, ["u_nothing"], auto=[K.RELAY_STAGES])


def test_schema_knows_the_key():
    s = schema.SCHEMA["properties"]["transport_keep_relays"]
    assert json.loads((Path(schema.__file__).parent / "die_plan.schema.json").read_text())["properties"]["transport_keep_relays"] == s


def test_kit_rtl_step(tmp_path):
    f, out = TB.EX / "die_plan_lanes.json", tmp_path / "o"
    assert TB.run(f, out, "elab", "bind") == 0
    P = json.loads(f.read_text())
    tn = "ta"
    top = next((out / "rtl").glob("*_bound_top.sv")).read_text()
    inst = re.findall(r"^\s*\w+ #\(.*?\) (\w+) \(", top, re.M)[0]
    texts = {}
    for key in (None, True):
        p = json.loads(json.dumps(P))
        p["partition_types"][tn]["relay_depth"] = [{"inst": "u_a", "port": "i", "side": "sink", "D": 1}]
        if key:
            p["transport_keep_relays"] = key
        g = tmp_path / f"{key}.json"
        g.write_text(json.dumps(p))
        kd = tmp_path / f"kit{key}"
        assert bind.main(["kit-rtl", str(g), "--out", str(out), "--type", tn, "--instance", inst, "--kit", str(kd)]) == 0
        texts[key] = "".join(x.read_text() for x in sorted(kd.glob("*.sv")))
        assert (kd / "kit_transport_keep.json").exists() == bool(key)
    assert re.search(r"ot_dp_dly #\([^;]*?u_y_xd", texts[None]) and re.search(r"ot_dp_dly_keep #\([^;]*?u_y_xd", texts[True])
