"""Build private measurement views for the t8/t72 DRT-0073 reproducer.

Usage: python3 leaf_access_probe.py KIT/macros NEW_DIRECTORY

Retain the exact signed-metal views, adding one local M4 routing obstruction
around each affected edge pin. The explicit PIN wins over its own OBS. The
window is the pin union padded one M4 pitch and clipped to the macro.
This changes the router's access search without extending any pin or
removing metal. The output is for a private experiment only. No override
maps or kits are updated.
"""
import argparse
from hashlib import sha256
import json
from pathlib import Path

# SHA-256 before and after the insertion. These windows apply only to the
# measured revisions. Never pick up a new abstract without re-measurement.
VIEWS = {
    "ot_s81sl_vn_b_tpl.lef": (
        {"hq_d[17]": (0, 63696, 221, 63816), "hq_d[2]": (0, 60528, 227, 60648)},
        "a03581d54e191db3bd490575e680c76ebf82c8de273abaa357bf472af5825e81",
        "1f6b44b2753b5890eaab494e6f980b92d179173b2632fa4f0b9c1e4db835cc60"),
    "ot_s81sl_vq_tpl.lef": (
        {"u[245]": (172633, 115632, 172800, 115752)},
        "af4495c8cafb1ca6590ad92d8f37971800e33099d79b3e20e9e5a357fe8d2b15",
        "c50f764dd1adfd45c74ed20312d2f0deb52ea6eb4da6c52e11d61a793e331741"),
    "ot_s81sl_vs.lef": (
        {"u[252]": (0, 165456, 227, 165576), "u[253]": (0, 165744, 185, 165864),
         "u[254]": (0, 165936, 467, 166056), "um_i[1]": (0, 167088, 227, 167208),
         "x_wd[3]": (0, 62832, 179, 62952)},
        "1f4e20cb383c30a1b323232ff57656a9900358cdc356b59b5f6324f1fa7afbfc",
        "84905a9a2a2ba9dbf0e3825cf546588e045bb5a2d52c6358eb1f5899075c99e2"),
}


def patch(src, rect):
    marker = b"\n  OBS\n"
    if src.count(marker) != 1:
        raise ValueError("expected one OBS block")
    coords = " ".join(f"{v/1000:.3f}" for v in rect)
    return src.replace(marker, marker + f"      LAYER M4 ;\n        RECT {coords} ;\n".encode())


def build(macros, out):
    changes = {}
    result = {}
    for name, (windows, before, after) in VIEWS.items():
        src = (macros / name).read_bytes()
        if sha256(src).hexdigest() != before:
            raise ValueError(f"{name}: unexpected source LEF")
        result[name] = src
        for rect in windows.values():
            result[name] = patch(result[name], rect)
        if sha256(result[name]).hexdigest() != after:
            raise ValueError(f"{name}: unexpected output LEF")
        changes[name] = dict(m4_obs_nm=windows, input_sha256=before, output_sha256=after)
    out.mkdir()
    (out / "DO_NOT_COUNT").write_text("pin access experiment\n")
    for name, content in result.items():
        (out / name).write_bytes(content)
    (out / "changes.json").write_text(json.dumps(changes, indent=2) + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("macros", type=Path)
    parser.add_argument("out", type=Path)
    args = parser.parse_args()
    build(args.macros, args.out)
