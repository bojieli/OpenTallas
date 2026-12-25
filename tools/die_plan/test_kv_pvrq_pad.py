import json, os, subprocess, sys, tempfile
H = os.path.dirname(os.path.abspath(__file__))
def mk(d, tdepth, vdepth, pipe_t=0):
    plan = {"partitions": [{"name": "pv_S_3", "type": "kv3_pv_v3"}], "partition_types": {"kv3_pv_v3": {"relay_depth": []}}}
    g = {"sink": "vport_WS_0", "sink_part": "pv_S_3", "members": [
        {"sink_port": "pr_t", "sink_bits": [[0, 13]], "source": "pvw_0__u_ctl.req_t", "landed_stages": tdepth, "lane": "A"},
        {"sink_port": "pr_valid", "sink_bits": [[0, 0]], "source": "pvw_0__u_ctl.req_valid", "landed_stages": vdepth, "lane": "B"}]}
    json.dump({"landing": [g]}, open(d + "/bus_groups.json", "w"))
    json.dump({"vport_WS_0.pr_t[%d]" % i: pipe_t for i in range(14)}, open(d + "/bind_core_input_pipe.json", "w"))
    json.dump(plan, open(d + "/plan.json", "w"))
    return d + "/plan.json"
def run(*a):
    return subprocess.run([sys.executable, "-I"] + list(a), capture_output=True, text=True)
def test_torn_then_padded():
    with tempfile.TemporaryDirectory() as d:
        p = mk(d, 40, 51)                       # one lane deepened by 11
        r = run(H + "/kv_pvrq_torn.py", d, p, "--emit", d + "/t.json")
        assert r.returncode == 3 and "TORN" in r.stdout
        t = json.load(open(d + "/t.json"))
        assert t[0]["port"] == "pr_t" and t[0]["add"] == 11
        assert run(H + "/rows_kv_pvrq_pad.py", p, d + "/o.json", "--table", d + "/t.json").returncode == 0
        o = json.load(open(d + "/o.json"))["partition_types"]["kv3_pv_v3"]["relay_depth"]
        assert o[0]["D"] == 11 and o[0]["inst"] == "vport_W" and o[0]["port"] == "pr_t"
        mk(d, 40 + 0, 51, pipe_t=11)            # the pad landed as a sink pipe: equal now
        assert run(H + "/kv_pvrq_torn.py", d, p).returncode == 0
def test_aligned():
    with tempfile.TemporaryDirectory() as d:
        assert run(H + "/kv_pvrq_torn.py", d, mk(d, 30, 30)).returncode == 0
