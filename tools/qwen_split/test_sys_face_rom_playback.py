#!/usr/bin/env python3
"""python3 -I tools/qwen_split/test_sys_face_rom_playback.py"""
import json, sys, unittest
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parent / 'die_plan'))
import sys_face_image as SFI
import sys_face_rom_playback as P

SEAM = {'CS_TXS': 7, 'CS_RXV': 7, 'CS_RXP': 7, 'CS_X3S': 8, 'SC_TX': 8, 'SC_X3': 8}
AGES = {'d2d_seam_c': SEAM, 'native59': {'dr_from_native_core': {'E5': {'rp_in': 501}}, 'last_ctl_to_vm_relay_d': 25}}


def cal_json():
    msgs = [dict(seg=s, src='C', tx_port=3, kind=9, cyc=100 + 4 * i + 7 * s, beat=i) for s in (0, 1) for i in range(4)]
    msgs += [dict(seg=s, src='K', tx_port=0, kind=3, beat=b, arrive=500 + b + 11 * s, cyc=0) for s in (0, 1) for b in range(32)]
    return dict(messages=msgs, die_stages=dict(SEAM), program=dict(layers=[dict(start=20)]))


def rom(land):
    cj = cal_json(); seam = SEAM
    out = {}
    for name, seg, start in (('L0', 1, 20), ('L1', 0, 0)):
        kv = sorted(m['cyc'] for m in cj['messages'] if m['seg'] == seg and m['src'] == 'C')
        last = max(m['arrive'] for m in cj['messages'] if m['seg'] == seg and m['src'] == 'K')
        vis = last + 2 + seam['CS_RXV'] + 4 + land + 2 - start
        out[name] = sorted([[c + seam['CS_X3S'] - 3 - start, 3, i] for i, c in enumerate(kv)] + [[vis, 4, 0], [vis + 2, 4, 1]])
    ev = dict(first_token=1000, T=[[3, 0, 128], [5000, 1, 4]], L0=out['L0'], L1=out['L1'])
    rows, _ = SFI.build(ev, SFI.bench_program())
    return SFI.viamap(rows)


class T(unittest.TestCase):
    def test_good(self):
        self.assertEqual(P.check(rom(532), cal_json(), AGES), [])

    def test_old_landing_caught(self):
        bad = P.check(rom(8), cal_json(), AGES)
        self.assertTrue(any('VIS' in b for b in bad) and any('COMPLETE' in b for b in bad), bad)

    def test_off_by_one_caught(self):
        self.assertTrue(P.check(rom(531), cal_json(), AGES))
        self.assertTrue(P.check(rom(533), cal_json(), AGES))

    def test_seam_mismatch_caught(self):
        cj = cal_json(); cj['die_stages']['CS_X3S'] = 6
        self.assertTrue(P.check(rom(532), cj, AGES))

    def test_roundtrip_rows(self):
        rows, _ = SFI.build(dict(first_token=1000, T=[[3, 0, 128], [5000, 1, 4]], L=[[10, 3, 0], [20, 4, 0], [22, 4, 1]]), SFI.bench_program())
        self.assertEqual(P.load_rows(SFI.viamap(rows)), {a: rows.get(a, 0) for a in range(4096)})


if __name__ == '__main__':
    unittest.main()
