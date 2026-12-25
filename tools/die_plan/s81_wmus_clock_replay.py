"""Replay the measured four-clock W MUS route on one specific exported DEF.

Use the instructions in s81_wmus_clock_replay.md. This opt-in transformation
produces a private candidate only. It runs no EDA tools and grants no credit.
"""
import argparse
import hashlib
import os
from pathlib import Path
import re
import tempfile


DONOR = "bd005888ff30127583653d2de2ca0661d0016a8315e6ba60a653d94e04a6cfc4"
CONTROL = "a89075fc9bebc712dfcb0b16977f9b2d678db1edb39bcc23914de913ebccc192"
CANDIDATE = "12ca8cd66536470663a00cada6642ac0ce6afe547b948ffeaf0a8110cccc51f9"
UNCHANGED = "62dad5d7cc55f43a6d4edf0134211b4cc2ba867906d742c02eb5076812964486"
VIEWS = {
    "dsfd_coll_lane_w_safe8_ntf.lef": "03271a8398bfd4258c4f5563990e005aac4a8b7450d1b175b00eba039907e845",
    "ot_s81_mu72_lnland_nst.lef": "7e7386df54dc286fd689ab8be6963321e503448a10ffcf5bd5416565b8b2f5bc",
    "ot_sram_1r1w_128x256_m1_r2c2.lef": "86f2608011f6d5903bea0aad4da167ff9d9bf120d23508d10b69db450a816eaf",
    "ot_sram_1r1w_32x128_m1.lef": "eaeda6a04d73124db159a54e0160ad4f5f72cc35375732b9b7d7a4c2bf42cbc9",
    "ot_sram_1r1w_512x128_m4_r2c2.lef": "bf018f2d8886b98a4a9644a788c8d26231d2d10eeb333c2b732cc5556233eca1",
}
# M7 entry x and measured SHA-256 of the original wire body, in DEF order.
CLOCKS = {
    "clk_c0": (156704, "534bfd19528eca9abe30e049f2e14b804ef629c4d88d84c1fbf5937a8e11dbac"),
    "clk_c3": (467744, "c902e722c8273de8a5010dbbdddcd0dfa14ee3e426e2f3420b92828fef557e74"),
    "clk_c6": (968864, "1f2055bfafed19cea48b7f501365f1009b67f7f4d0241311972e70bf3e0647a6"),
    "clk_c9": (1279904, "85645c8b2e2e339bede1c9e0757b5b2f8ffb9c3f5f7292e8c9dee0a4aa8c28b6"),
}
HEADER = re.compile(rb"\s*-\s+(clk_c[0369])\s+\(")


def route(clock):
    """M6 lower branch drops one 64 nm track. Three upper branches rise two."""
    entry, _ = CLOCKS[clock]
    pin = entry - 8
    jog = entry - 128 if clock == "clk_c0" else entry + 128
    top = 366048 if clock == "clk_c0" else 366112
    return (
        f"      + ROUTED M6 ( {min(pin, jog)} {top} 16 ) ( {max(pin, jog)} * 16 )\n"
        f"      NEW M7 ( {entry} 365600 16 ) ( * 365800 0 )\n"
        f"      NEW M6 ( {min(entry, jog)} 365600 16 ) ( {max(entry, jog)} * 16 )\n"
        f"      NEW M7 ( {jog} 365600 16 ) ( * {top} 16 )\n"
        f"      NEW M6 ( {jog} {top} ) VIA67\n"
        f"      NEW M5 ( {pin} {top} ) VIA56\n"
        f"      NEW M6 ( {entry} 365600 ) VIA67\n"
        f"      NEW M6 ( {jog} 365600 ) VIA67 ;\n"
    ).encode("ascii")


def digest(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def _transform(src, dst):
    """This intentionally accepts only one OpenROAD export, not arbitrary DEF."""
    whole = hashlib.sha256()
    fixed = hashlib.sha256()
    seen = set()
    for line in src:
        whole.update(line)
        fixed.update(line)
        dst.write(line)
        m = HEADER.match(line)
        if not m:
            continue
        key = m[1].decode("ascii")
        if key in seen or b";" in line or b"( PIN " + m[1] + b" )" not in line or b"ck[0]" not in line:
            raise ValueError(f"unexpected clock header for {key}")
        seen.add(key)
        old = hashlib.sha256()
        for segment in src:
            whole.update(segment)
            old.update(segment)
            if b";" in segment:
                break
        else:
            raise ValueError(f"unterminated clock {key}")
        if old.hexdigest() != CLOCKS[key][1]:
            raise ValueError(f"changed donor route for {key}")
        dst.write(route(key))
    if seen != CLOCKS.keys():
        raise ValueError("missing clock route")
    if whole.hexdigest() != CONTROL or fixed.hexdigest() != UNCHANGED:
        raise ValueError("unexpected source DEF or changed geometry outside four clocks")


def replay(odb, control, views, out):
    if out.exists() or out.is_symlink():
        raise FileExistsError(out)
    if digest(odb) != DONOR:
        raise ValueError("unexpected W MUS donor ODB")
    if {p.name: digest(p) for p in views.glob("*.lef")} != VIEWS:
        raise ValueError("expected the five measured macro LEFs")
    with tempfile.TemporaryDirectory(dir=out.parent) as directory:
        candidate = Path(directory) / "candidate.def"
        with control.open("rb") as src, candidate.open("xb") as dst:
            _transform(src, dst)
        if digest(candidate) != CANDIDATE:
            raise ValueError("replayed candidate differs from measured DEF")
        os.link(candidate, out)  # Publish only complete output, without replacement.


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("odb", "control", "views", "out"):
        parser.add_argument("--" + name, type=Path, required=True)
    replay(**vars(parser.parse_args()))
    print("W MUS candidate DEF SHA-256", CANDIDATE)


if __name__ == "__main__":
    main()
