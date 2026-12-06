#!/usr/bin/env python3
"""Run the live-base real-controller witness with the repaired V trunk tap."""

import argparse
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

LEAF = "native_composite_pv_S_7_pvg0_p3"
PORT = "s1__pv2"
RTL = (
    "rtl/common/ot_dp_clk_landing_ca.sv",
    "rtl/common/ot_dp_clk_landing.sv",
    "rtl/common/ot_meso_fifo.sv",
    "rtl/hdc/nearhbm/ot_qwen_tp8_pv_wide_ctl_tbf.sv",
    "rtl/lib/ot_rst_relay_bounded32.sv",
)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for arg in ("bind", "boot", "v_paths", "out"):
        parser.add_argument(arg, type=Path)
    args = parser.parse_args()
    test = Path(__file__).resolve().parent
    root = test.parents[2]
    args.out.mkdir(parents=True, exist_ok=True)
    cone = args.out / "cone.sv"
    subprocess.run([sys.executable, str(test / "extract.py"), "--controller", "--boot-ages",
                    str(args.boot), str(args.bind), str(cone)], check=True)
    row, = [r for r in json.loads(args.v_paths.read_text())
            if (r["sink"], r["port"], r["lo"]) == (LEAF, PORT, 128)]
    assert (row["source"], row["source_lo"], row["source_hi"]) == ("vport_WS_3.out_v_hi", 384, 511)

    text = cone.read_text()
    trunk = re.search(r"ot_dp_dly #\(\.W\(512\), \.D\((\d+)\)\) u_d35_vport_W_out_v_hi_t", text)
    terminal = re.search(r"ot_dp_dly_keep #\(\.W\(1\), \.D\((\d+)\)\) u_pd2_d35_vport_W_out_v_hi_511_pvg0_p3_35", text)
    trunk_depth, terminal_depth = int(trunk[1]), int(terminal[1])
    assert trunk_depth + terminal_depth == row["land_v"]
    delta = row["target"] - row["land_v"]
    assert delta > 1 and delta == row["delta"]
    for tag, output, extra in (("repair", "padded", delta), ("mutate", "mutant", delta - 1)):
        start = rf"ot_dp_dly #\(\.D\(\d+\),\.W\(128\)\) {tag}\(\.clk\(clk\),\.d\(vword\),\.q\({output}\)\);"
        stage = f"{tag}_trunk"
        replacement = (
            f"wire [127:0] {stage};\n"
            f"ot_dp_dly #(.D({extra}), .W(128)) {tag}_extend "
            f"(.clk(clk), .d(d35_vport_W_out_v_hi_t[511:384]), .q({stage}));\n"
            f"ot_dp_dly_keep #(.D({terminal_depth}), .W(128)) {tag}_tail "
            f"(.clk(clk), .d({stage}), .q({output}));"
        )
        text, n = re.subn(start, replacement, text)
        assert n == 1, tag
    cone.write_text(text)

    inputs = [args.boot, args.v_paths, cone] + [args.bind / "rtl" / name for name in
                ("bind_cells.sv", "kv3_pv_v7_part.sv", "kv3_hub_C_part.sv", "qwen_kvsys_bound_top.sv")]
    dependencies = [inputs[3]]
    for rel in RTL:
        path = args.out / Path(rel).name
        path.write_bytes(subprocess.check_output(["git", "-C", root, "show", f"HEAD:{rel}"]))
        dependencies.append(path)
        inputs.append(path)
    with (args.out / "inputs.sha256").open("w") as fh:
        for path in inputs:
            with path.open("rb") as fp:
                fh.write(f"{hashlib.file_digest(fp, 'sha256').hexdigest()}  {path}\n")
    sim = args.out / "cone.vvp"
    subprocess.run(["iverilog", "-g2012", "-s", "cone", "-o", sim, cone, *dependencies], check=True)
    print(f"Shared V trunk {trunk_depth}+{delta}, terminal tail {terminal_depth}, total {row['target']}; "
          f"mutant trunk extension {delta - 1}", flush=True)
    subprocess.run(["vvp", sim], check=True)


if __name__ == "__main__":
    main()
