import json, subprocess, sys, tempfile, pathlib
import qc_pipe_pad_table as T

BASE = {"members": [{"id": "x[0:1]<-s@1", "sink": "u_t_0_0", "sink_port": "n_a", "pad": 12, "bound": 20, "landed": 20, "lane": "L"}]}
HERE = pathlib.Path(__file__).parent


def test_row_adds_to_pad_only():
    o = T.build([BASE], [("u_t_0_0", "n_a", 2)])["members"][0]
    assert (o["pad"], o["bound"], o["landed"]) == (14, 20, 20)


def _rtl(d, bus, depth, n):
    (d / "t.sv").write_text("\n".join(f"    ot_dp_dly #(.W(1), .D({depth})) u_pd{depth}_{bus}_{i} (.clk(clk), .d(a), .q(b));" for i in range(n)))


def _run(tmp, pad, depth):
    tab = tmp / "tab.json"
    m = dict(BASE["members"][0], pad=pad)
    tab.write_text(json.dumps({"members": [m]}))
    lat = tmp / "lat.json"
    lat.write_text(json.dumps({"buses": [{"lane": "L", "bus_in": "na_i00", "width": 3}]}))
    rtl = tmp / "rtl"
    rtl.mkdir(exist_ok=True)
    _rtl(rtl, "na_i00", depth, 3)
    return subprocess.run([sys.executable, str(HERE / "check_pad_realised.py"), str(tab), str(lat), str(rtl)], capture_output=True).returncode


def test_realised_pad_passes_and_off_by_one_or_three_fail():
    with tempfile.TemporaryDirectory() as d:
        tmp = pathlib.Path(d)
        assert _run(tmp, 14, 14) == 0
        assert _run(tmp, 14, 13) == 1   # RTL one short
        assert _run(tmp, 14, 15) == 1
        assert _run(tmp, 15, 14) == 1   # table +1
        assert _run(tmp, 17, 14) == 1   # table +3
