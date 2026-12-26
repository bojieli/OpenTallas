#!/usr/bin/env python3
"""P-N59-LAND-CONST-DRIFT (QC-R3-N59 11-29): generic boot playback of the QC sys_face_cfg ROM image (no simulator).

Reads sys_face_cfg.viamap.hex (ot_rom_4096x72_m8 via map), plays the boot records at rows 2048.. into the T / L / E calendar
stores exactly as the face's config writes do, decodes the L calendar (L0 = entries below the segment-1 base, L1 = from the
base) into pin-cycle events, and checks KVSLOT / VIS / COMPLETE against expectations derived INDEPENDENTLY of the image
compiler, from the bind and the pair calendar:
    KVSLOT[i] = kv_x3_send[i] + CS_X3S - 3 - start
    VIS       = last RESULT arrive + 2 + CS_RXV + 4 + N59_LAND + 2 - start          COMPLETE = VIS + 2
with CS_* from the bind (qc_bind_consumer_ages d2d_seam_c) and N59_LAND = n59_land_from_bind (E5 rp_in + relay D + 6).
usage: sys_face_rom_playback.py --rom sys_face_cfg.viamap.hex --pair-calendar calendar.json --ages ages.json [--land N]
exit 0 = every word matches; 1 = mismatch (each printed)."""
import argparse
import json
import sys
from pathlib import Path

BOOT_BASE = 2048
CAL_OUT_EDGES = 1
TARGET_NAME = {3: 'T', 4: 'L', 5: 'E', 6: 'FIRST'}


def load_rows(text):
    phys = [int(x, 16) for x in text.split()]
    if len(phys) != 512:
        raise ValueError(f'viamap must have 512 rows, got {len(phys)}')
    rows = {}
    for a in range(4096):
        w = 0
        for b in range(72):
            if (phys[a // 8] >> (b * 8 + a % 8)) & 1:
                w |= 1 << b
        rows[a] = w
    return rows


def play(rows):
    cal = {'T': {}, 'L': {}, 'E': {}}
    first = None
    l_base = 0
    a = BOOT_BASE
    while True:
        w = rows[a]
        t = (w >> 68) & 15
        if t == 15:
            break
        addr, data = (w >> 60) & 255, w & 0xFFFFFFFF
        if t == 6:
            first = data
        elif t == 4 and addr & 0x80:
            l_base = data
        elif t in (3, 4, 5):
            cal[TARGET_NAME[t]][addr & 0x7F] = data
        else:
            raise ValueError(f'row {a}: unknown boot target {t}')
        a += 1
        if a >= 4096:
            raise ValueError('no END boot record')
    return cal, first, l_base


def decode(entries, gap_ext=0):
    """entries {idx: word} in index order -> [(pin cycle, class, arg)]; gap_ext 3: T calendar of a face with 17-bit gaps, rep[2:0] = high gap bits"""
    ev, prev = [], 0
    for i in sorted(entries):
        e = entries[i]
        dt, port, kind, beat, rep = e >> 18, (e >> 14) & 7, (e >> 10) & 15, (e >> 5) & 31, e & 31
        if gap_ext:
            dt, rep = dt | (rep & (1 << gap_ext) - 1) << 14, 0
        c = prev + dt
        for r in range(rep + 1):
            ev.append((c + r + CAL_OUT_EDGES, port, (kind << 5) | (beat + r)))
        prev = c + rep
        if (e >> 17) & 1:
            break
    return ev


def expected_l(cal_json, seam, land, seg, start):
    msgs = cal_json['messages']
    kv = sorted((m for m in msgs if m.get('seg', 0) == seg and m['src'] == 'C' and m['tx_port'] == 3), key=lambda m: m['cyc'])
    r = sorted((m for m in msgs if m.get('seg', 0) == seg and m['src'] == 'K' and m['tx_port'] == 0 and m['kind'] == 3),
               key=lambda m: m['beat'])
    if len(kv) != 4 or len(r) != 32:
        raise ValueError(f'seg {seg}: need 4 KVN + 32 RESULT messages, got {len(kv)} / {len(r)}')
    vis = r[-1]['arrive'] + 2 + seam['CS_RXV'] + 4 + land + 2 - start
    return {'KVSLOT': [m['cyc'] + seam['CS_X3S'] - 3 - start for m in kv], 'VIS': vis, 'COMPLETE': vis + 2}


def check(rom_text, cal_json, ages, land=None):
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'die_plan'))
    import n59_land_from_bind as NB
    seam = ages['d2d_seam_c']
    land = NB.land_edges(ages) if land is None else land
    for k, v in seam.items():
        if cal_json['die_stages'][k] != v:
            return [f'pair calendar die_stages {k}={cal_json["die_stages"][k]} != bind seam {v}']
    cal, first, base = play(load_rows(rom_text))
    idx = sorted(cal['L'])
    # split at the segment-1 base entry index
    l0_entries = {i: cal['L'][i] for i in idx if i < base}
    l1_entries = {i - base: cal['L'][i] for i in idx if i >= base}
    got = {'L0': decode(l0_entries), 'L1': decode(l1_entries)}
    start0 = cal_json['program']['layers'][0]['start']
    want = {'L0': expected_l(cal_json, seam, land, 1, start0), 'L1': expected_l(cal_json, seam, land, 0, 0)}
    bad = []
    for name in ('L0', 'L1'):
        ev = got[name]
        kvs = [c for c, k, a in ev if k == 3]
        vis = [c for c, k, a in ev if k == 4 and a == 0]
        cmp_ = [c for c, k, a in ev if k == 4 and a == 1]
        for what, g, w in (('KVSLOT', kvs, want[name]['KVSLOT']), ('VIS', vis, [want[name]['VIS']]),
                           ('COMPLETE', cmp_, [want[name]['COMPLETE']])):
            if g != w:
                bad.append(f'{name} {what}: rom {g} != expected {w} (land {land})')
    return bad


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--rom', required=True)
    ap.add_argument('--pair-calendar', required=True)
    ap.add_argument('--ages', required=True, help='qc_bind_consumer_ages.py BIND --native-dr output')
    ap.add_argument('--land', type=int, help='override the bind-derived N59_LAND (negative controls)')
    a = ap.parse_args(argv)
    bad = check(Path(a.rom).read_text(), json.loads(Path(a.pair_calendar).read_text()), json.loads(Path(a.ages).read_text()), a.land)
    for b in bad:
        print('MISMATCH', b)
    print('PLAYBACK', 'FAIL' if bad else 'PASS')
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
