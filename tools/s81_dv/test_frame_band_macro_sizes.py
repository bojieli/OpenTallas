#!/usr/bin/env python3
"""S81-CALVIEW2: every frame_band_macros.json entry's size_um equals the SIZE of the LEF it names."""
import json, re, subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def lef_text(p):
    f = ROOT / p
    return f.read_text() if f.is_file() else subprocess.run(['git', '-C', str(ROOT), 'show', 'HEAD:' + p], capture_output=True, text=True, check=True).stdout


def test_frame_band_macro_sizes_match_named_lef():
    d = json.loads((ROOT / 'physical/die_plan/s81/inputs/frame_band_macros.json').read_text())
    size, bad = {}, []
    for m, bands in d['masters'].items():
        for b, entries in bands.items():
            for e in entries:
                p = e['lef']
                if p not in size:
                    s = re.search(r'SIZE\s+([\d.]+)\s+BY\s+([\d.]+)', lef_text(p))
                    size[p] = [float(s[1]), float(s[2])]
                w = size[p][::-1] if e['orient'] in ('R90', 'R270', 'MXR90', 'MYR90') else size[p]
                if w != e['size_um']:
                    bad.append((m, b, e['inst'], e['size_um'], w))
    assert not bad, bad[:5]


if __name__ == '__main__':
    test_frame_band_macro_sizes_match_named_lef()
    print('PASS S81-FRAME-BAND-MACRO-SIZES')
