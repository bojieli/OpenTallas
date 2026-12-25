"""cb16_pads.py counts the x head corridor pad (qfd_dv_s5_xhead3 N_PAD / S_PAD) as the source offset of a CB16 leg."""
import json
import subprocess
import sys
from pathlib import Path

TOOL = Path(__file__).with_name("cb16_pads.py")
H0, H1 = "dvs_E0.u_core.u_sub.u_xh0", "dvs_E0.u_core.u_sub.u_xh1"
# node tile -> per leg (producing tile, head that feeds its tap, head word, extra landed-minus-as-built of that tap)
NODES = {"u_t_1_0": (("u_t_0_0", H0, "s_d", 0), ("u_t_0_1", H1, "s_d", 1)),    # aligned only with S_PAD counted
         "u_t_1_1": (("u_t_0_2", H0, "s_d", 0), ("u_t_0_3", H1, "s_d", 0)),    # n_b one cycle early
         "u_t_1_2": (("u_t_2_0", H0, "n_d", 0), ("u_t_2_1", H1, "n_d", 0))}    # n_b two cycles early (N_PAD 3 / 1)


def run(tmp_path, xh1_params="#(.N_PAD(1)) "):
    c = lambda t: f"c16_E0_0.{t}"
    sinks, landing, names = {}, [], {"sl_E0_hc0.u_u_xh0": H0, "sl_E0_hc1.u_u_xh1": H1}
    for node, legs in NODES.items():
        names[f"p0.{node}"] = c(node)
        for side, (prod, head, word, off) in zip(("n_a", "n_b"), legs):
            names[f"p0.{prod}"] = c(prod)
            sinks[f"{c(prod)}.tap[0]"] = ["pin", f"{head}.{word}[0]", 2 + off, False]
            landing.append({"sink": c(prod), "members": [{"sink_port": "tap", "sink_bits": [[0, 0]], "source": head,
                                                          "asbuilt_stages": 2}]})
            sinks[f"{c(node)}.{side}[0]"] = ["pin", f"{c(prod)}.t_out[0]", 1, False]
    (tmp_path / "rtl").mkdir()
    (tmp_path / "rtl" / "qwen_compute_bound_top.sv").write_text("  m_hc0 sl_E0_hc0 (\n  );\n  m_hc1 sl_E0_hc1 (\n  );\n")
    for n, par in ((0, "#(.N_PAD(3), .S_PAD(1)) "), (1, xh1_params)):
        (tmp_path / "rtl" / f"m_hc{n}.sv").write_text(f"    qfd_dv_s5_xhead3 {par}u_u_xh{n} (\n        .ck(ck));\n")
    for name, obj in (("bind_sinks.json", sinks), ("bind_names.json", names),
                      ("bus_groups.json", {"die": "t", "landing": landing}), ("r8.json", {"members": []})):
        (tmp_path / name).write_text(json.dumps(obj))
    return subprocess.run([sys.executable, str(TOOL), str(tmp_path), str(tmp_path / "r8.json"), str(tmp_path / "out.json")],
                          capture_output=True, text=True)


def test_head_pad_is_the_source_offset(tmp_path):
    r = run(tmp_path)
    assert r.returncode == 0, r.stderr
    got = {(m["sink"].split(".")[1], m["sink_port"]): m["pad"] for m in json.loads((tmp_path / "out.json").read_text())["members"]}
    assert got == {("u_t_1_1", "n_b"): 1, ("u_t_1_2", "n_b"): 2}


def test_head_without_pad_record_stops(tmp_path):
    r = run(tmp_path, xh1_params="")
    assert r.returncode != 0 and "no readable N_PAD / S_PAD record" in r.stderr
    assert not (tmp_path / "out.json").exists()
