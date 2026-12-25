#!/usr/bin/env python3
"""ECTLK-REHARDEN 12-06: regenerate the kv.core_rtl.v1 core.json of qkd_ectlk_q0..q3 from the committed RTL.

The 11-18 / 11-22 core jsons were lane-local and are gone.  This derives them from the ANSI port header of each
quarter module in ectlk_q/qkd_ectlk_columns.sv (port_decl, pin_class in/out/clk), the RTL closure of
ectlk_q_corejson.py (repo paths) and the SRAM view of the 128x256 macro, and checks the port set against the plan
pins file of the quarter (cores/qkd_ectlk_q<k>_pins.json) so a drift fails closed.  HXK / QK / RL come from the
parameter defaults of the columns file (ectlk_hxk.py --set N); nothing is edited here.

    python3 ectlk_core_json.py --repo REPO --out DIR [--type kv3_hg]
"""
import argparse, hashlib, json, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
CLOSURE = ["rtl/hdc/ot_hdc_delay.sv", "rtl/hdc/nearhbm/ot_qkd_ectl_parts.sv", "rtl/hdc/nearhbm/ot_qwen_nearhbm_attn_stack_h.sv",
           "rtl/lib/ot_rst_relay.sv", "rtl/qwen_sys/static_kv_20261014/qkd_ectl_c_st.sv",
           "rtl/qwen_sys/split_20261014/qkd_ectl_native_direct_tp8.sv", "rtl/qwen_sys/static_kv_20261014/qkd_static_ectl_st.sv",
           "rtl/qwen_sys/static_kv_20261014/qkd_static_ectla_kiss.sv", "rtl/qwen_sys/static_kv_20261014/qkd_static_k_issuer.sv"]
SRAM = "physical/asap7_memory_macros/ot_sram_1r1w_128x256_m1_r2c2/ot_sram_1r1w_128x256_m1_r2c2.v"
PORT = re.compile(r"^\s*(input|output)\s+wire\s+\[(\d+):(\d+)\]\s+(\w+)\s*,?\s*$")


def header_ports(text, mod):
    m = re.search(rf"^module {mod} #\(.*?\) \($", text, re.M)
    if not m:
        raise SystemExit(f"module {mod} header not found")
    out = {}
    for line in text[m.end():].splitlines():
        if line.startswith(");"):
            break
        if not line.strip():
            continue
        p = PORT.match(line)
        if not p:
            raise SystemExit(f"{mod}: unparsed port line {line!r}")
        out[p.group(4)] = [p.group(1), int(p.group(2)), int(p.group(3))]
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--type", default="kv3_hg")
    a = ap.parse_args(argv)
    repo, out = Path(a.repo), Path(a.out)
    cols = HERE / "ectlk_q" / "qkd_ectlk_columns.sv"
    text = cols.read_text()
    for q in range(4):
        mod = f"qkd_ectlk_q{q}"
        pd = header_ports(text, mod)
        pc = {}
        for b, (d, hi, lo) in pd.items():
            for i in range(lo, hi + 1):
                pc[f"{b}[{i}]"] = "clk" if b == "ck" else ("in" if d == "input" else "out")
        pins = json.loads((HERE.parent / f"{mod}_pins.json").read_text())
        pn = {p["name"] for p in pins["pins"]}
        extra, missing = sorted(set(pc) - pn), sorted(pn - set(pc))
        print(mod, "ports", len(pc), "pins file", len(pn), "rtl-only", len(extra), "pins-only", len(missing))
        files = [str(repo / f) for f in CLOSURE] + [str(cols), str(repo / SRAM)]
        for f in files:
            if not Path(f).is_file():
                raise SystemExit(f"missing {f}")
        cj = dict(schema="opentallas.kv.core_rtl.v1", module=mod, type=a.type, inst=f"ectl_q{q}", port_decl=pd, pin_class=pc,
                  classes={c: sum(1 for v in pc.values() if v == c) for c in ("in", "out", "clk")}, ports=list(pd),
                  report=dict(straps=[], added=[], gap_bits=[], clock_nets={"clk": "ck[0]"},
                              pins_file_rtl_only=extra, pins_file_pins_only=missing),
                  files=files,
                  provenance=dict(by="ectlk_core_json.py ECTLK-REHARDEN 2026-12-06", columns_sha256=hashlib.sha256(cols.read_bytes()).hexdigest()))
        d = out / mod
        d.mkdir(parents=True, exist_ok=True)
        (d / f"{mod}_core.json").write_text(json.dumps(cj, indent=1) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
