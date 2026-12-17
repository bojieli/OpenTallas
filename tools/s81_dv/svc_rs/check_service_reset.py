#!/usr/bin/env python3
"""Exercise the S81 service reset patch against the pinned private die input.

Run with python3 check_service_reset.py path/to/die_j6_h8_gp1076.v.
The reduced PC bench separately checks both cell models and the reset polarity.
"""
import argparse
from pathlib import Path
from tempfile import TemporaryDirectory

from apply_service_reset import repair


def check(source: Path) -> None:
    original = source.read_bytes()
    with TemporaryDirectory() as tmp:
        path = Path(tmp)
        fixed = path / "fixed.v"
        repair(source, fixed)
        result = fixed.read_bytes()
        differences = [(a, b) for a, b in zip(original.splitlines(), result.splitlines()) if a != b]
        if len(differences) != 16 or len(result) != len(original):
            raise ValueError("unexpected edit count")
        for sid, (before, after) in enumerate(differences):
            instance = f" rinv_rsv_{sid:02d} (".encode()
            if instance not in before or after != before.replace(b"INVx2_", b"BUFx8_"):
                raise ValueError(f"unexpected edit at service {sid}")
        try:
            repair(source, fixed)
        except FileExistsError:
            if fixed.read_bytes() != result:
                raise ValueError("existing output was modified")
        else:
            raise ValueError("expected exclusive output creation")
        partial = path / "partial.v"
        partial.write_bytes(original.replace(b"INVx2_", b"BUFx8_", 1))
        for bad in (partial, fixed):
            try:
                repair(bad, path / "bad.v")
            except ValueError:
                if (path / "bad.v").exists():
                    raise ValueError("rejected input created output")
            else:
                raise ValueError("accepted a modified input")
        if source.read_bytes() != original:
            raise ValueError("source changed")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    check(parser.parse_args().source)
    print("PASS 16 cell types changed, remaining bytes preserved, overwrite and drift rejected")
