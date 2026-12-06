import shutil
import subprocess
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import head_lep_status_tb as T  # noqa: E402

RTL = Path(__file__).resolve().parents[2] / "rtl/common/ot_dp_clk_landing.sv"


def collect(name, ready, fault, ro, fo):
    return (f"    ot_dp_landing_collect #(.N({len(ready)})) {name} (\n        .clk(clk), .rst_n(rn), .ready_i({{{', '.join(ready)}}}),\n"
            f"        .fault_i({{{', '.join(fault)}}}), .ready_o({ro}), .fault_o({fo}));\n")


def die(d, ring_stages):
    """ring piece: face flop of the West status, optional relay stages, one aggregate; hub: face + 2-input aggregate"""
    d.mkdir()
    w = collect("u_cland_agg_1", ["cland_ok_coll_i0"], ["cland_bad_coll_i0"], "cland_up_ready_o", "cland_up_fault_o")
    face = lambda: ("    ot_dp_landing_face u_cland_face_ready_i (.clk(clk), .d(cland_dn_ready_i), .q(cland_dn_fq_ready_i));\n"
                    "    ot_dp_landing_face u_cland_face_fault_i (.clk(clk), .d(cland_dn_fault_i), .q(cland_dn_fq_fault_i));\n")
    r, cur = face(), ("cland_dn_fq_ready_i", "cland_dn_fq_fault_i")
    for k in range(ring_stages):
        nxt = (f"cland_sin_r_agg_i_{k}", f"cland_sin_f_agg_i_{k}")
        r += collect(f"u_cland_sin_agg_i_{k}", [cur[0]], [cur[1]], *nxt)
        cur = nxt
    r += collect("u_cland_agg_1", [cur[0]], [cur[1]], "cland_up_ready_o", "cland_up_fault_o")
    h = face() + collect("u_cland_up_lepk_o0", ["cland_dn_fq_ready_i", "cland_ok_lepf_i0"],
                         ["cland_dn_fq_fault_i", "cland_bad_lepf_i0"], "cland_up_ready_lepk_o0", "cland_up_fault_lepk_o0")
    (d / "hd_lep0N_w_part.sv").write_text(w)
    (d / "ot_s81hd_lep0N.sv").write_text(r)
    (d / "hd_lep0N_h_part.sv").write_text(h)
    top = ""
    for inst, ups, dns in (("lep0N_w", "o", None), ("lep0N", "o", "w"), ("lep0N_h", "lepk_o0", "r")):
        top += f"    m_{inst} {inst} (\n"
        if dns:
            top += "".join(f"        .cland_dn_{k}_i(cland_mon_{dns}_{k}),\n" for k in ("ready", "fault"))
        tag = {"lep0N_w": "w", "lep0N": "r", "lep0N_h": "h"}[inst]
        top += "".join(f"        .cland_up_{k}_{ups}(cland_mon_{tag}_{k}),\n" for k in ("ready", "fault"))
        top += "        .clk(clk)\n    );\n"
    (d / "top.sv").write_text(top)
    stages = {"agg": {"i": [{"xy_um": [1, 1]}] * ring_stages}} if ring_stages else {}
    return dict(partition_types={"hd_lep0N": {"clock": {"landing_status_input_stages": stages}}, "hd_lep0N_h": {}, "hd_lep0N_w": {}})


def run(tmp_path, stages, base_stages, claim=None):
    import json
    p, b = die(tmp_path / "new", stages), die(tmp_path / "base", base_stages)
    if claim is not None:
        p = die(tmp_path / "claim", claim)
    (tmp_path / "p.json").write_text(json.dumps(p)); (tmp_path / "b.json").write_text(json.dumps(b))
    return T.main([str(tmp_path / "new"), str(tmp_path / "new/top.sv"), str(tmp_path / "s.sv"), "--base-pub", str(tmp_path / "base"),
                   "--base-top", str(tmp_path / "base/top.sv"), "--plan", str(tmp_path / "p.json"), "--base-plan", str(tmp_path / "b.json")])


def test_depth_follows_the_plan_stage(tmp_path):
    assert run(tmp_path, 1, 0) == 0


def test_a_stage_the_plan_does_not_claim_is_refused(tmp_path):
    assert run(tmp_path, 2, 0, claim=1) == 3


@pytest.mark.skipif(not shutil.which("iverilog"), reason="no iverilog")
def test_bench_passes_and_catches_an_early_ready(tmp_path):
    assert run(tmp_path, 1, 0) == 0
    face = RTL.read_text()
    mods = "".join(face[face.index(f"module {m}"):face.index("endmodule", face.index(f"module {m}")) + 10] + "\n"
                   for m in ("ot_dp_landing_collect", "ot_dp_landing_face"))
    (tmp_path / "m.sv").write_text(mods)
    for define, want in ((None, "PASS"), ("-DOT_LEPK_STATUS_MUT=0", "FAIL")):
        cmd = ["iverilog", "-g2012", "-DOT_LEPK_STATUS_MAIN", "-s", "tb_lepk_status_main", "-o", str(tmp_path / "s.vvp")]
        cmd += ([define] if define else []) + [str(tmp_path / "s.sv"), str(tmp_path / "m.sv")]
        subprocess.run(cmd, check=True)
        out = subprocess.run(["vvp", str(tmp_path / "s.vvp")], capture_output=True, text=True, check=True).stdout
        assert [x for x in out.splitlines() if x.startswith("LEPK_STATUS")][0].endswith(want)
