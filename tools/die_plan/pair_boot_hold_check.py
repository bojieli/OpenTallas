#!/usr/bin/env python3
"""Does the KV die's boot hold outlast the ROM die's boot?  Run on every compiled pair image.

The KV die sends the first link epoch HOLD clocks after it releases the ROM die's reset pad (ot_pair_boot_hold).  The ROM die
answers nothing back, so by then it must have left reset, loaded its boot table and, with qc_start_o, started its blocks.  All
counts are KV clocks: the ROM die runs on the forwarded KV clock.

  pad -> first loader clock = receiver (FLUSH + SYNC + 1) + travel to the reset root + published release of the glue + face stages
  boot                      = max(rows + 5, calendar load)          one row per clock (qfd_sys_face_lctx3_core S_BOOT)
  needed                    = kv lag + pad -> loader + boot + after boot + allowance      must be <= HOLD

kv lag: HOLD counts from the hold module's own rom_rst_n input.  The reset still travels to its pad and the epoch strobe to
its pad; where the reset needs more clocks, the difference is missing from HOLD.  Give both lengths from the KV bind; a slower
strobe is no credit.

The rows are counted in the via map the ROM gets (sys_face_cfg.viamap.hex), not in the compiler's JSON.  A table without END
fails.  The path lengths have no default: they belong to the bind the image is made for.
exit 0 = fits, 1 = does not fit or no END row, 2 = bad input
"""
import argparse
import gzip
import json
import sys
from pathlib import Path

BOOT_BASE, ROWS, END = 2048, 4096, 15       # qfd_sys_face_lctx3_core BOOT_BASE; ot_rom_4096x72_m8; target field [71:68]
ROW_FIXED = 5                               # 4 clocks before the first row takes effect, 1 for the END row
CAL_LOAD = 66                               # ot_qwen_d2d_cal_seq loads its calendar in parallel


class HoldError(ValueError):
    pass


def boot_rows(text):
    """rows before END in the boot part of a sys_face_cfg via map"""
    phys = [int(x, 16) for x in text.split()]
    if len(phys) != ROWS // 8:
        raise HoldError(f"via map has {len(phys)} lines, expected {ROWS // 8}")
    for a in range(BOOT_BASE, ROWS):
        if sum(((phys[a // 8] >> (b * 8 + a % 8)) & 1) << (b - 68) for b in range(68, 72)) == END:
            return a - BOOT_BASE
    raise HoldError("boot table has no END row")


def needed(rows, release, root_travel, after_boot, reset_path, strobe_path, allowance=10, flush=512, sync=3, face=5):
    start = flush + sync + 1 + root_travel + release + face
    return max(reset_path - strobe_path, 0) + start + max(rows + ROW_FIXED, CAL_LOAD) + after_boot + allowance


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("viamap", help="sys_face_cfg.viamap.hex[.gz] of the image")
    ap.add_argument("--bind-reset", required=True, help="bind_reset.json of the ROM die's bind (parts.glue.release)")
    ap.add_argument("--root-travel", type=int, required=True, help="clocks from the reset receiver to the reset root")
    ap.add_argument("--after-boot", type=int, required=True, help="clocks from boot_done until the last block has its start")
    ap.add_argument("--reset-path", type=int, required=True, help="KV clocks from the hold module's rom_rst_n input to the reset pad")
    ap.add_argument("--strobe-path", type=int, required=True, help="KV clocks from the hold module's go_o to the epoch pad")
    ap.add_argument("--hold", type=int, default=2048, help="HOLD of ot_pair_boot_hold in the KV bind")
    ap.add_argument("--allowance", type=int, default=10)
    a = ap.parse_args(argv)
    try:
        if min(a.root_travel, a.after_boot, a.allowance, a.reset_path, a.strobe_path) < 0:
            raise HoldError("negative clock count")
        raw = Path(a.viamap).read_bytes()
        text = (gzip.decompress(raw) if raw[:2] == b"\x1f\x8b" else raw).decode()
        rel = json.loads(Path(a.bind_reset).read_text())["parts"]["glue"]["release"]
        if type(rel) is not int or rel <= 0:
            raise HoldError(f"parts.glue.release is {rel!r}")
    except (HoldError, OSError, KeyError, TypeError, ValueError) as e:
        print(f"PAIR-BOOT-HOLD BAD-INPUT {type(e).__name__}: {e}")
        return 2
    try:
        n = boot_rows(text)
    except HoldError as e:
        print(f"PAIR-BOOT-HOLD FAIL {e}")
        return 1
    except ValueError as e:
        print(f"PAIR-BOOT-HOLD BAD-INPUT {e}")
        return 2
    need = needed(n, rel, a.root_travel, a.after_boot, a.reset_path, a.strobe_path, a.allowance)
    print(f"PAIR-BOOT-HOLD {'PASS' if need <= a.hold else 'FAIL'} rows={n} needed={need} hold={a.hold} margin={a.hold - need} "
          f"(release={rel} root_travel={a.root_travel} after_boot={a.after_boot} reset_path={a.reset_path} strobe_path={a.strobe_path} allowance={a.allowance})")
    return 0 if need <= a.hold else 1


if __name__ == "__main__":
    sys.exit(main())
