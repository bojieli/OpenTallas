"""Rebuild the S81 QRX C view from its signed database in a fresh private directory.

Use OpenROAD 26Q3-1510-g6cb3f2b704 on the same dsdv_bksel_c__qrx_1117 ODB
for each input. Export detail with write_abstract_lef -bloat_factor 0, cuts
with abstract_exact.py AE_CUTS_ODB, and stacks with pinstack_odb.py defaults.
Supply the unmodified plan LEF, plus these three exports and the ODB. The
formation tool at 83dafa63b7336ddf052517c1f6ece52d2f2f36f9 is the reference.
This helper never installs the output.
"""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys


HERE = Path(__file__).resolve().parent
SOURCE = json.loads((HERE / "s81_signed_sources.json").read_text())["dsdv_bksel_c"]
DETAIL = "5c51e461195ed5d87b4267cee1c143d2f587ae565d661772752d0c60c04e09c5"
STACK = "9319bd069269d758f29ff0606cd3fcb9ae2e80ac1805213ab859ecacbcb760cf"
NARROW = "ca6bb3734a4aa47fca082892c013aa77eacad0223ef92382344425531626f229"
SUBSET = "73fed2be95e2e7978c66e74f53cd4e4db52783822e345a4f84510be7637a7b37"
ENGINE = "41fbf403aee9e10cbecfdbbe195f45ddef9ea5715014ca0965464665983c50da"


def check(path, expected):
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1 << 20), b""):
            digest.update(block)
    if digest.hexdigest() != expected:
        raise ValueError(f"{path} failed the QRX SHA256 check")


def restrict_access(base, stacks):
    """Keep the on-track clock aperture. Unpublished metal becomes OBS during form."""
    old = b"RECT  386.388 129.12 386.436 129.6 ;"
    if base.count(old) != 1 or old not in base.partition(b"  END ck[0]")[0]:
        raise ValueError("unexpected QRX clock landing")
    base = base.replace(old, b"RECT  386.400 129.12 386.424 129.6 ;")
    # Preserve the signed clock terminal without exposing the internal trunk.
    stacks["ck[0]"]["stack"] = []
    # Both M6 wire extensions stop 50 nm from another routed shape. Keep the
    # terminal's M3, M4 and M5 access and publish the M6 segment as OBS.
    for pin in ("f_s_n[674]", "f_s_n[751]"):
        stack = stacks[pin]["stack"]
        stacks[pin]["stack"] = [rect for rect in stack if rect[0] != "M6"]
    return base, stacks


def stage(odb, base, detail, cuts, stack, dest, engine):
    for path, digest in ((odb, SOURCE["odb"]), (base, SOURCE["base"]), (detail, DETAIL),
                         (cuts, SOURCE["cuts"]), (stack, STACK), (engine, ENGINE)):
        check(path, digest)
    view = dest / "dsdv_bksel_c.lef"
    report = dest / "receipt.json"
    narrowed, subset = dest / "narrow.lef", dest / "subset.json"
    raw, stacks = restrict_access(base.read_bytes(), json.loads(stack.read_text()))
    dest.mkdir()
    narrowed.write_bytes(raw)
    subset.write_text(json.dumps(stacks, sort_keys=True))
    check(narrowed, NARROW)
    check(subset, SUBSET)
    subprocess.run([sys.executable, "-IB", engine, "form", "--base", narrowed,
                    "--detail", detail, "--out", view, "--layers", "M4,M5,M6",
                    "--pin-stack", subset, "--receipt", report, "--cuts", cuts,
                    "--require-cuts"], check=True)
    result = json.loads(report.read_text())
    check(view, SOURCE["view"])
    if (result["verdict"] != "OK" or result["real_metal_exposed_um2"]
            or result["pins_without_access"] or result["pin_eol"]
            or result["cut_obs_added"] != {"V4": 3487, "V5": 631}
            or result["cuts_sha256"] != SOURCE["cuts"] or result["detail_sha256"] != DETAIL
            or result["base_sha256"] != NARROW or result["out_sha256"] != SOURCE["view"]):
        raise ValueError("unexpected QRX view receipt")
    return view


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for arg in ("odb", "base", "detail", "cuts", "stack", "dest"):
        parser.add_argument(arg, type=Path)
    parser.add_argument("--engine", type=Path, default=HERE / "abstract_exact.py",
                        help="path to the reference abstract_exact.py if using an older branch")
    print(stage(**vars(parser.parse_args())))
