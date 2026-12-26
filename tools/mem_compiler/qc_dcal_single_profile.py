#!/usr/bin/env python3
"""Personalise the one ROM of qfd_sysface_cseq_single_rom from a pair image (d2d_cal_image*.svh, compute end).

Rows of ot_rom_64x64_m2: 0..31 {RX i, TX i}; 32..49 {START[2k+1], START[2k]}; 50 {TX_SEG1, PERIOD};
51 {TX_SEG2, RX_SEG1}; 52 {ADM_OFS, RX_SEG2}; 53 {FIRST_OFS, ADM_LEN}; 54..63 zero.
  qc_dcal_single_profile.py IMAGE.svh --out DIR
"""
from __future__ import annotations
import argparse
import hashlib
import json
import re
from pathlib import Path
import qc_dcal_profile as Q
import rom_gen

SCALARS = dict(PERIOD='D2D_TOKEN_PERIOD', TX_SEG1='D2D_CAL_C_TX_SEG1', RX_SEG1='D2D_CAL_C_RX_SEG1',
               TX_SEG2='D2D_CAL_C_TX_SEG2', RX_SEG2='D2D_CAL_C_RX_SEG2', ADM_OFS='D2D_ADM_OFS',
               ADM_LEN='D2D_ADM_LEN', FIRST_OFS='D2D_FIRST_TOKEN')


def literal(text: str, name: str) -> int:
    m = re.findall(r'\blocalparam\b[^;=]*\b' + name + r"\s*=\s*(?:\d+'([hd]))?([0-9a-fA-F_]+)\s*;", text)
    if len(m) != 1:
        raise ValueError(f'expected one literal {name}, found {len(m)}')
    return int(m[0][1].replace('_', ''), 16 if m[0][0] == 'h' else 10)


def extract(text: str) -> dict:
    p = Q.extract_sv(text, 'D2D_CAL_C')
    if len(p['TX']) != 32:
        raise ValueError('32 calendar entries expected')
    start = literal(text, 'D2D_CAL_START')
    p['START'] = [(start >> (20 * i)) & 0xfffff for i in range(36)]
    if start >> 720:
        raise ValueError('START wider than 36 x 20 bits')
    p.update({k: literal(text, v) for k, v in SCALARS.items()})
    return p


def pack(p: dict) -> list[int]:
    s = p['START']
    if s[0] != 0 or any(b - a < 4 for a, b in zip(s, s[1:])) or p['PERIOD'] - s[-1] < 4:
        raise ValueError('START must begin at 0 and leave 4 edges between runs (ROM read of the next START)')
    if p['ADM_OFS'] <= 70 or p['FIRST_OFS'] < p['ADM_OFS'] + p['ADM_LEN'] + 4:
        raise ValueError('admission run overlaps the image load or the first token')
    if any(not 0 <= p[k] < 1 << 32 for k in SCALARS):
        raise ValueError('scalar outside 32 bits')
    w = Q.pack_profile(dict(TX=p['TX'], RX=p['RX']))
    for k in range(18):
        w[32 + k] = s[2 * k] | s[2 * k + 1] << 32
    for r, (lo, hi) in enumerate([('PERIOD', 'TX_SEG1'), ('RX_SEG1', 'TX_SEG2'), ('RX_SEG2', 'ADM_OFS'), ('ADM_LEN', 'FIRST_OFS')]):
        w[50 + r] = p[lo] | p[hi] << 32
    return w


def personalise(text: str, out: Path, instance: str = 'qc_dcal_single', macro: Path = Q.MACRO) -> dict:
    spec = rom_gen.spec_from_sheet(macro)
    words = pack(extract(text))
    out.mkdir(parents=True, exist_ok=True)
    image = out / f'{instance}.hex'
    image.write_text(''.join(f'{w:016x}\n' for w in words))
    rec = rom_gen.personalise_instance(spec, words, instance + '_r0_c0', out)
    manifest = {'schema': 'opentallas.rom-personalisation.v1', 'macro': Q.NAME, 'ecc': 'none', 'image': image.name,
                'image_sha256': rom_gen.asap7.sha256_file(image), 'data_bits': 64, 'tile_data_bits': 64, 'instances': [rec],
                'content_signature': rom_gen.die_signature([rec]),
                'viamap_set_sha256': hashlib.sha256(rec['viamap_sha256'].encode()).hexdigest(),
                'source_image_sha256': hashlib.sha256(text.encode()).hexdigest()}
    mf = out / f'{instance}.personalisation.json'
    mf.write_text(json.dumps(manifest, indent=2, sort_keys=True) + '\n')
    check = rom_gen.verify_personalisation(mf, image, macro)
    if check['verdict'] != 'PASS':
        raise ValueError(f'ROM content verification failed: {check}')
    (out / f'{instance}.viamap.hex').write_bytes((out / rec['viamap']).read_bytes())     # +OT_ROM_DIR simulation name
    return {'manifest': mf.name, 'viamap': rec['viamap'], 'viamap_sha256': rec['viamap_sha256']}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('image', type=Path)
    ap.add_argument('--out', type=Path, required=True)
    a = ap.parse_args()
    print(json.dumps(personalise(a.image.read_text(), a.out), indent=2))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
