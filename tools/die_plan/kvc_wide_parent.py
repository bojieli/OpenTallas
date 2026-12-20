"""Generate a private wide-port RTL overlay for the KV hub C r17 binding.

Run kvc_wide_parent.py PARENT_RTL CHILD_RTL FRESH_OUTPUT. The producer
registers two extra PV age bits above the legacy packed bytes and one
calendar delay bit above the legacy attention bundle. Preserve those
ports and the original D3 / D44 / D4 pipeline lengths.

With --c5-programme PAIR_REGEN_DIR, specialize the R17 calendar for
the reviewed varF8 reference and replay all contexts using Icarus.
The default overlay only widens the interfaces.

This tool emits only the four replacement RTL files and their hashes.
The binding owner must regenerate kit receipts, boot image, timing models
and clock constraints before a physical trial. Do not overlay an active kit.
"""

import argparse
import hashlib
import json
import sys
from pathlib import Path

HUB = "kv3_hub_C_part_bound.sv"
FACE = "qkd_kvs_attn_fl_r17.sv"
ATTN = "qkd_kvs_attn_r17.sv"
PV = "ot_qwen_tp8_pv_wide_ctl_tbfw.sv"
NARROW = "ot_qwen_tp8_pv_wide_ctl_tbf.sv"
PV_SOURCE = Path(__file__).resolve().parents[2] / "rtl/hdc/nearhbm" / PV
PV_SHA256 = "704bc1f6b34da08d17ec014426897b2c7128ffb6f36ad4557b5ea0bc0adc6bb3"

# The child leaf explicitly reorders age_pv before its RF1 wrapper.
# Refuse to infer this packing from pin counts on a different child.
CHILD = {
    "qkd_kvs_ctl.sv": "40f4bdef6b42bdf1cbe87b39a9aa2b7d0e96150832524231e21f88eef3d6c3bf",
    "qkd_kvs_ctl__rf1_inner.sv": "390ca5a47e3c4f6dde9c126e495e076a54742e2ef8a452a10b7088c8e6c387a7",
    "qkd_kvs_ctl_nc32__leaf.sv": "0a627038c4825dd1b997049fb4ce3cfa52bb569e25d2b24fdbd94018672875bc",
    "qkd_kv_ctl_c32_dcfg_wide.sv": "5c4a0856f97a4cacc31f6409be1b72e7f6ecb6c5452e0257d7a21c210a8e420e",
}

PARENT = {
    "kv3_hub_C_part_bound.sv": "0abb5664dab419543ac40a5a774bcbb1c297164e2f6de1dd65d9fba817437398",
    "qkd_kvs_attn_fl_r17.sv": "f2dd68ed80de066ccd070357d76aa259e914597489c7a55dd27529706f5a53bc",
    "qkd_kvs_attn_r17.sv": "9bf79a357661216a22094a5d5531606f954894ed6ef7a67a1b298bb5405a6928",
    "ot_qwen_tp8_pv_wide_ctl_tbf.sv": "1f957048be8cca2607dc27fd134993ed969c7bb6cd218412d8919934b656cf35",
}

EDITS = {
    HUB: [
        ("[15:0] w_kvs_ctl_dcfg_age_pv", "[17:0] w_kvs_ctl_dcfg_age_pv", 1),
        ("[15:0] d3_kvs_ctl_dcfg_age_pv", "[17:0] d3_kvs_ctl_dcfg_age_pv", 1),
        ("[15:0] d44_kvs_ctl_dcfg_age_pv", "[17:0] d44_kvs_ctl_dcfg_age_pv", 1),
        *[
            (
                f".W(16), .D({d})) u_d{d}_kvs_ctl_dcfg_age_pv",
                f".W(18), .D({d})) u_d{d}_kvs_ctl_dcfg_age_pv",
                1,
            )
            for d in (3, 44)
        ],
        ("[108:0]", "[109:0]", 3),
        (".W(109), .D(4)) u_d4_kvs_ctl_o_attn", ".W(110), .D(4)) u_d4_kvs_ctl_o_attn", 1),
        (
            "ot_qwen_tp8_pv_wide_ctl_tbf #(.END_FLOOR(1), .FIRST_INPUT_AGE(127)",
            "ot_qwen_tp8_pv_wide_ctl_tbfw #(.END_FLOOR(1), .FIRST_INPUT_AGE(511)",
            2,
        ),
        (
            ".cfg_fia(d3_kvs_ctl_dcfg_age_pv[15:8])",
            ".cfg_fia({d3_kvs_ctl_dcfg_age_pv[17], d3_kvs_ctl_dcfg_age_pv[15:8]})",
            1,
        ),
        (
            ".cfg_fia(d44_kvs_ctl_dcfg_age_pv[7:0])",
            ".cfg_fia({d44_kvs_ctl_dcfg_age_pv[16], d44_kvs_ctl_dcfg_age_pv[7:0]})",
            1,
        ),
    ],
    FACE: [("[108:0]", "[109:0]", 2), (".W(109)", ".W(110)", 1)],
    ATTN: [
        ("D_RL=255", "D_RL=511", 1),
        (".D_RL(255)", ".D_RL(511)", 1),
        ("[23:0] cfg_cal", "[24:0] cfg_cal", 1),
        ("[23:0] cfg_q", "[24:0] cfg_q", 1),
        ("c_dr=cfg_q[15:8],c_fd=cfg_q[23:16];", "c_fd=cfg_q[24:17];\n wire [8:0] c_dr=cfg_q[16:8];", 1),
        ("c_dr>8'(D_RL)", "c_dr>9'(D_RL)", 1),
        ("[108:0] i_ctl", "[109:0] i_ctl", 1),
        (
            "[7:0] attn_cal__cfg_cal__1 = i_ctl[31:24]",
            "[8:0] attn_cal__cfg_cal__1 = {i_ctl[109], i_ctl[31:24]}",
            1,
        ),
    ],
}


def digest(data):
    return hashlib.sha256(data).hexdigest()


def checked(directory, expected):
    files = {}
    for name, want in expected.items():
        data = (directory / name).read_bytes()
        if digest(data) != want:
            raise ValueError(f"unrecognized binding input {name}")
        files[name] = data
    return files


def widen(name, text):
    for old, new, count in EDITS[name]:
        if text.count(old) != count:
            raise ValueError(f"expected {count} copies of {old!r} in {name}")
        text = text.replace(old, new)
    return text


def generate(parent, child, output, *, c5_programme=None):
    checked(child, CHILD)
    source = checked(parent, PARENT)
    replacements = {name: widen(name, source[name].decode()).encode() for name in EDITS}
    replacements.update(checked(PV_SOURCE.parent, {PV: PV_SHA256}))
    calendar = None
    if c5_programme is not None:
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        from kvc_bound_calendar import bind_calendar
        calendar = bind_calendar(c5_programme, replacements)
    receipt = {
        "schema": "kvc_wide_parent.v1",
        "child_sha256": CHILD,
        "parent_sha256": PARENT,
        "remove": [NARROW],
        "replacements_sha256": {k: digest(v) for k, v in replacements.items()},
    }
    if calendar:
        receipt["calendar"] = calendar
    output.mkdir()
    for name, data in replacements.items():
        (output / name).write_bytes(data)
    (output / "wide_parent.json").write_text(json.dumps(receipt, indent=2) + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("parent_rtl", type=Path)
    parser.add_argument("child_rtl", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--c5-programme", type=Path)
    args = parser.parse_args()
    generate(args.parent_rtl, args.child_rtl, args.output, c5_programme=args.c5_programme)
