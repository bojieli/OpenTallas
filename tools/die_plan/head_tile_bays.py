"""Replay the reviewed six-tap HEAD tile clock sites on a fresh private copy.

python3 -I tools/die_plan/head_tile_bays.py CLEARED_ROOT --out NEW_ROOT

CLEARED_ROOT contains run_kit.sh, _rtl and hd_tile generated with the cleared
ID straps. The 643 moves use zero-based indices in the original die_spots.tsv.
Give the parent the resulting hd_tile/die_spots.tsv in that same order.

This replays one placement, without solving for other layouts. The 82 generic
clock bays come from the reviewed post-PDN dump. Recheck physical access,
occupancy and PG on the new database before using the result. No gate is run.
"""
import argparse
import hashlib
from pathlib import Path
import re
import shutil

HERE = Path(__file__).resolve().parent
MOVES = HERE / "head_tile_bays.tsv"
GENERIC = HERE / "head_tile_generic_bays.tsv"
TRIAL = "e67e5ea4aa8611ec3f784ee7892baef7a54c569baa541362ddb9d4e062566c62"
LIVE = "4745efb55a5f303059f3d05051ab95094d69aaa7026ed617cfd5d543df9b7c83"
RUNNER = "5b053212d361888a70f1ac3ecacb4364abe58764ca4a15fe2d5e35ffd5dabeb9"
IMAGE = "306687cec21658fe5f7a63f5ddc48c30469bd19d74c3971dad9caf03a8da0ad9"
REVIEWED = {
    "plan_pins.json": "18f57f17744fcf6e96ac5cc9eb19ed94194b2225399c9c48bca77098c2b82133",
    "pins.json": "ee82d1e509ce899c02393d0645a9649c1a1bc139714af20105178a3901c4070c",
    "obs_gcell_cap.tcl": "ca1d1f2d2b1d763676cf727e3186b503da97a619dbcfe97d48d75055c37a34be",
    "clock_taps.tcl": "8ac292d9b17089cafdec02095fd8f8fadd459abcf286d539ea7fbd3e827be85c",
    "io.tcl": "26622e3b3faf652b24d9e47eef20440caa8b79d6014cf4871f388a568db8c935",
    "config.mk": "90c6c055e9612e6ff7c52aadc8b4ddc4c23de507a36afacd6794f9fdf2d7ba03",
    "macro_place.tcl": "bfa8145e8f8637d68d9d4f393b9a894103cda6232020a8046a3e893e48f7013e",
    "macros/ot_s81hd_elemA_cv.lef": "17786be2c2d65d9635844dbe598871d9ee51048b5b418068f9bccd31c897dd3c",
    "macros/ot_s81hd_elemB_cv.lef": "da3694b459011242245b718bdab8c76d57b652e11d540d0a2e854c0326517795",
    "stack13.lef": "e96e8a98aa6980911fc4be5ef9bab39ff2c9ee781cfc9433e1f4635c440d9b84",
    "die_bays.py": "6bf31746184a009ef483ff6b20b139e757f13bc9d38ce8dc81b2db11a53cf747",
    "die_bays.tcl": "fcd33e30352fb107b32b1e6b80b0b7d8e0e7f74f68e5591fe16ba414eb1217cf",
    "die_bays_off.tcl": "d8c1b31135d2118da23ca0d807b8fe4776d3a17ce302d72b12f2ccfe4aa84b61",
    "post_pdn_bays_chain.tcl": "5dadef7821b725c99cf3c7f37775e98f95ea12cf229599c56b03d62d0c6f55f9",
    "post_drt_bays_chain.tcl": "a786901b80abfff365d9a1ebb9de0b0b0335b5493e12e053428f562f8cad6cfe",
    "pdn.tcl": "f291af552f579148e843a20e704063ba69d2eb4214d6af4b5b12f7f47374ef25",
    "face_flops.tcl": "ccd0016ab867efb462441b432ae791fc7d9b87f4a1379469ff36cac693913e2a",
    "clock_binding.json": "090f40e8ae44d9f42a1d056d1f605a63941eda1c2b0a971d4406e2e78c0e55d0",
    "die_spots.tsv": "e4f26b6011723fc8f2245e4666f6e25bb51f567aabb0befb1b9b8261f6290e00",
}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def check(data, expected, label):
    require(hashlib.sha256(data).hexdigest() == expected, f"unreviewed {label}")


def rect(line):
    # Both pinned tables use three decimals in micrometres.
    return tuple(int(s.replace(".", "")) for s in line.split("\t")[:4])


def obstacles(io):
    # Square A and B masters from the pinned LEFs and macro_place.tcl.
    for x in (17292, 371556):
        for y in (9252, 380748):
            yield x, y, x + 319680, y + 319680
    yield 216012, 734988, 501132, 1020108
    # Retain the 1 um ID strap and spine pin clearance.
    for line in io.decode().splitlines():
        if "ID strap" in line or "die spine tap" in line:
            x, y, w, h = (round(float(s) * 1000) for s in re.findall(r"\d+\.\d+", line))
            yield x - w//2 - 1000, y - h//2 - 1000, x + w//2 + 1000, y + h//2 + 1000


def validate(original, moved, fixed):
    require(len(original) == len(moved) == 3756, "wrong site count")
    rows = {}
    for i, (old, box) in enumerate(zip(original, moved)):
        a, b, c, d = box
        require((c-a, d-b) == (1620, 270) and a % 54 == b % 270 == 0, f"site grid {i}")
        require(4320 <= a < c <= 704160 and 4320 <= b < d <= 1032480, f"core bounds {i}")
        require((b - old[1]) % 540 == 0, f"row parity {i}")
        require(all(a >= r or c <= l or b >= t or d <= s for l, s, r, t in fixed),
                f"fixed obstruction at {i}")
        rows.setdefault(b, []).append(a)
    for xs in rows.values():
        xs.sort()
        require(all(y - x >= 1620 + 108 for x, y in zip(xs, xs[1:])), "site spacing")


def replay(source, fixed):
    check(source, REVIEWED["die_spots.tsv"], "die_spots.tsv")
    header, *lines = source.decode().splitlines()
    original = list(map(rect, lines))
    moved = original.copy()
    last = -1
    for row in MOVES.read_text().splitlines()[1:]:
        i, x, y = map(int, row.split())
        require(last < i < len(moved), "bad site index")
        moved[i] = (x, y, x + 1620, y + 270)
        require(moved[i] != original[i], "redundant site move")
        last = i
    generic = GENERIC.read_bytes()
    fixed = list(fixed)
    for row in generic.decode().splitlines()[1:]:
        a, b, c, d = rect(row)
        fixed.append((a-108, b, c+108, d))
    validate(original, moved, fixed)
    body = ["\t".join(f"{n/1000:.3f}" for n in box) for box in moved]
    result = ("\n".join([header, *body]) + "\n").encode()
    check(result, TRIAL, "candidate sites")
    live = generic + "".join(line + "\tM9\tdie_clock\n" for line in body).encode()
    check(live, LIVE, "post-PDN bay list")
    return result


def stage(source, out):
    source = source.resolve(strict=True)
    require(not out.resolve().is_relative_to(source), "output inside source")
    require({p.name for p in source.iterdir()} == {"_rtl", "hd_tile", "orfs_image", "run_kit.sh"},
            "expected a fresh single-type kit root")
    for path in source.rglob("*"):
        require(not path.is_symlink() and (path.is_dir() or path.is_file()), f"unsafe input {path}")
        require(path.name not in {"run", "signoff", "stage1", "preflight_history", ".no_stage2", "DO_NOT_COUNT"}
                and path.suffix not in {".odb", ".log"}, f"not a fresh kit: {path}")
    kit = source / "hd_tile"
    require((source / "_rtl").is_dir() and (kit / "rtl").is_dir(), "missing kit RTL")
    for name, expected in REVIEWED.items():
        check((kit / name).read_bytes(), expected, name)
    check((source / "orfs_image").read_bytes(), IMAGE, "ORFS image")
    runner = (source / "run_kit.sh").read_bytes()
    check(runner, RUNNER, "runner")
    result = replay((kit / "die_spots.tsv").read_bytes(), obstacles((kit / "io.tcl").read_bytes()))

    out.mkdir(mode=0o700)
    (out / "DO_NOT_COUNT").touch()
    dest = out / "hd_tile"
    dest.mkdir()
    for flag in ("DO_NOT_COUNT", ".no_stage2"):
        (dest / flag).touch()
    shutil.copytree(source / "_rtl", out / "_rtl")
    shutil.copy2(source / "orfs_image", out)
    shutil.copytree(kit, dest, dirs_exist_ok=True, ignore=shutil.ignore_patterns("preflight.json", "die_spots.tsv"))
    (dest / "die_spots.tsv").write_bytes(result)
    for name, expected in REVIEWED.items():
        check((dest / name).read_bytes(), TRIAL if name == "die_spots.tsv" else expected, name)
    # Only expose the private runner after all checks. The original stays untouched.
    script = out / "run_kit.sh"
    first, rest = runner.split(b"\n", 1)
    script.write_bytes(first + b"\nexport OT_AUTO_EXPORT=0 OT_STAGE2_CLOSE=0\n" + rest)
    script.chmod(0o755)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("source", type=Path)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    try:
        stage(args.source, args.out)
    except (ValueError, OSError) as error:
        parser.error(str(error))
    print("Private HEAD tile kit staged. Repeat preflight before use.")
