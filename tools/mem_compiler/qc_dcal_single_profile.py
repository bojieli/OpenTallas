#!/usr/bin/env python3
"""Personalise the one ROM of qfd_sysface_cseq_single_rom from a pair image (d2d_cal_image*.svh, compute end).

Rows of ot_rom_64x64_m2: 0..31 {RX i, TX i}; 32..49 {START[2k+1], START[2k]}; 50 {TX_SEG1, PERIOD};
51 {TX_SEG2, RX_SEG1}; 52 {ADM_OFS, RX_SEG2}; 53 {FIRST_OFS, ADM_LEN}; 54..63 zero.
  qc_dcal_single_profile.py IMAGE.svh --face-rom sys_face_cfg.viamap.hex --out DIR [--t-gap-ext 3]

The face has a second ROM with the token calendar (u_rom, sys_face_image.py).  Both must come from the same pair image, or the
face faults at the first run: the content is refused if first token, period or any of the 36 run starts differ.
DIR also gets a copy of the face ROM, because +OT_ROM_DIR sends every ROM model to one folder.
"""
from __future__ import annotations
import argparse
import hashlib
import json
import re
import sys
from pathlib import Path
import qc_dcal_profile as Q
import rom_gen

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'qwen_split'))
import sys_face_image as F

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


def read_face(viamap: str, t_gap_ext: int = 0) -> dict:
    """first token, END cycles and run starts (cycle, is token run) of the face ROM, as its calendar engine plays them.
    t_gap_ext 3 = the engine of mk_glue_gap.py (GX 3): rep[2:0] are the high bits of the gap, there are no bursts."""
    if t_gap_ext not in F.T_GAP_EXT:
        raise ValueError(f'gap extension {t_gap_ext} not in {F.T_GAP_EXT}')
    phys = [int(x, 16) for x in viamap.split()]
    if len(phys) != 512:
        raise ValueError('face ROM: 512 physical rows expected')
    first, dts = [], {}
    for a in range(F.BOOT_BASE, 4096):
        w = sum(((phys[a // 8] >> (b * 8 + a % 8)) & 1) << b for b in range(72))
        target, addr, data = w >> 68, w >> 60 & 0xff, w & 0xffffffff
        if target == 15:
            break
        if target == F.TARGET['FIRST']:
            first.append(data)
        if target == F.TARGET['T']:
            dts[addr] = data
    else:
        raise ValueError('face ROM: no end of the boot records')
    if len(first) != 1 or sorted(dts) != list(range(len(dts))) or not dts:
        raise ValueError('face ROM: one first token and a gapless token calendar expected')
    cyc, runs, ends = F.CAL_OUT_EDGES, [], []
    for i in range(len(dts)):
        v = dts[i]
        gap, rep = v >> 18, v & 31
        if t_gap_ext:
            if rep >> t_gap_ext:
                raise ValueError('face ROM: burst in a token calendar with an extended gap')
            gap, rep = gap | rep << 14, 0
        cyc += gap
        kind, arg = v >> 14 & 7, v >> 5 & 0x1ff
        # the RTL's cal_exp: a token run, or a layer start other than stage 1 (L0 rides the token run)
        if kind in (0, 5) and (arg & 128 or (arg & 64 and arg & 63 != 1)):
            runs.append((cyc, bool(arg & 128)))
        if kind == 1 and arg & 4:
            ends.append(cyc)
        cyc += rep
        if (v >> 17 & 1) != (i == len(dts) - 1):
            raise ValueError('face ROM: last flag not on the last token calendar entry')
    return dict(first=first[0], ends=ends, runs=runs)


def check_face(p: dict, face: dict) -> None:
    """refuse a face token calendar that isn't the link image's."""
    bad = []
    if face['first'] + F.GO_OFS != p['FIRST_OFS']:
        bad.append(f"first token {face['first']} + {F.GO_OFS}, link image {p['FIRST_OFS']}")
    if face['ends'] != [p['PERIOD']]:
        bad.append(f"period {face['ends']}, link image {p['PERIOD']}")
    want = [(s + F.GO_OFS, i == 0) for i, s in enumerate(p['START'])]
    if face['runs'] != want:
        k = next((i for i, (a, b) in enumerate(zip(face['runs'], want)) if a != b), min(len(face['runs']), len(want)))
        bad.append(f"start table: {len(face['runs'])} runs for {len(want)}, first difference at run {k}: "
                   f"{face['runs'][k:k + 1]}, link image {want[k:k + 1]}")
    if bad:
        raise ValueError("the face's token calendar is not from this pair image: " + '; '.join(bad))


def personalise(text: str, face_rom: str, out: Path, instance: str = 'qc_dcal_single', macro: Path = Q.MACRO, t_gap_ext: int = 0) -> dict:
    spec = rom_gen.spec_from_sheet(macro)
    p = extract(text)
    words = pack(p)
    check_face(p, read_face(face_rom, t_gap_ext))
    out.mkdir(parents=True, exist_ok=True)
    image = out / f'{instance}.hex'
    image.write_text(''.join(f'{w:016x}\n' for w in words))
    rec = rom_gen.personalise_instance(spec, words, instance + '_r0_c0', out)
    manifest = {'schema': 'opentallas.rom-personalisation.v1', 'macro': Q.NAME, 'ecc': 'none', 'image': image.name,
                'image_sha256': rom_gen.asap7.sha256_file(image), 'data_bits': 64, 'tile_data_bits': 64, 'instances': [rec],
                'content_signature': rom_gen.die_signature([rec]),
                'viamap_set_sha256': hashlib.sha256(rec['viamap_sha256'].encode()).hexdigest(),
                'source_image_sha256': hashlib.sha256(text.encode()).hexdigest(),
                'face_rom_viamap_sha256': hashlib.sha256(face_rom.encode()).hexdigest()}
    if t_gap_ext:
        manifest['face_t_gap_bits'] = 14 + t_gap_ext
    mf = out / f'{instance}.personalisation.json'
    mf.write_text(json.dumps(manifest, indent=2, sort_keys=True) + '\n')
    check = rom_gen.verify_personalisation(mf, image, macro)
    if check['verdict'] != 'PASS':
        raise ValueError(f'ROM content verification failed: {check}')
    (out / f'{instance}.viamap.hex').write_bytes((out / rec['viamap']).read_bytes())     # +OT_ROM_DIR simulation name
    (out / 'sys_face_cfg.viamap.hex').write_text(face_rom)
    return {'manifest': mf.name, 'viamap': rec['viamap'], 'viamap_sha256': rec['viamap_sha256']}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('image', type=Path)
    ap.add_argument('--face-rom', type=Path, required=True, help="sys_face_cfg.viamap.hex of the face's token calendar")
    ap.add_argument('--out', type=Path, required=True)
    ap.add_argument('--t-gap-ext', type=int, choices=F.T_GAP_EXT, default=0, help='as given to sys_face_image.py: 3 only for a face built with mk_glue_gap.py')
    a = ap.parse_args()
    print(json.dumps(personalise(a.image.read_text(), a.face_rom.read_text(), a.out, t_gap_ext=a.t_gap_ext), indent=2))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
