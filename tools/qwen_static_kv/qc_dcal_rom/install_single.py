#!/usr/bin/env python3
"""Emit a new QC bind recipe whose face sequencer (qfd_sysface_cseq_single) takes the whole pair image from one ROM.

  install_single.py RECIPE.json IMAGE.svh FACE_ROM.viamap.hex NEW_DIR [--t-gap-ext 3]

FACE_ROM is the face's token calendar (sys_face_cfg.viamap.hex); one made from another pair image is refused.
NEW_DIR gets the ROM content, one RTL file with the module names of qfd_sysface_cseq_single.sv (the sequencer from
qfd_sysface_cseq_single_rom.sv, qfd_sysface_land_pad unchanged) and the recipe.  Opt-in: no recipe on main uses it.
A later pair image needs only new content (qc_dcal_single_profile.py); logic, pins and floorplan stay."""
import argparse
import hashlib
import json
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / 'tools/mem_compiler'))
import qc_dcal_single_profile as S

OLD = 'rtl/qwen_split/qfd_sysface_cseq_single.sv'
NEW = 'rtl/qwen_split/qfd_sysface_cseq_single_rom.sv'
CORE = 'rtl/qwen_sys/d2d_static_20261015/ot_qwen_d2d_cal_seq_rom64_core.sv'
MACRO = 'physical/asap7_memory_macros_v2/ot_rom_64x64_m2/ot_rom_64x64_m2_bb.v'


def alias_text(viamap):
    old, new = (ROOT / OLD).read_text(), (ROOT / NEW).read_text()
    pad = re.findall(r'^module qfd_sysface_land_pad\b.*?^endmodule\b', old, re.M | re.S)
    if len(pad) != 1 or new.count('module qfd_sysface_cseq_single_rom #(') != 1 or new.count('parameter IMAGE_VIAMAP = ""') != 1:
        raise ValueError('unexpected text of the sequencer sources')
    new = new.replace('module qfd_sysface_cseq_single_rom #(', 'module qfd_sysface_cseq_single #(')
    return new.replace('parameter IMAGE_VIAMAP = ""', f'parameter IMAGE_VIAMAP = "{viamap}"') + '\n' + pad[0] + '\n'


def install(recipe, image, face_rom, out, t_gap_ext=0):
    recipe, image, face_rom, out = (Path(p).resolve() for p in (recipe, image, face_rom, out))
    recipe.relative_to(ROOT), out.relative_to(ROOT)
    r = json.loads(recipe.read_text())
    if (recipe.parent / r.get('base', '.')).resolve() != ROOT:
        raise ValueError('recipe base must resolve to this repository')
    if out.exists() and any(out.iterdir()):
        raise ValueError('output must be a new empty folder')
    # The image must be the one the sequencer's parameters stand for: same CTL_PAD / EP_SKEW rules as at elaboration.
    out.mkdir(parents=True, exist_ok=True)
    c = S.personalise(image.read_text(), face_rom.read_text(), out / 'content', t_gap_ext=t_gap_ext)
    rel = lambda p: str(Path(p).relative_to(ROOT))
    alias = out / 'qfd_sysface_cseq_single.sv'
    alias.write_text(alias_text(rel(out / 'content' / c['viamap'])))
    extra = [rel(alias), CORE, MACRO]
    for k in ('files', 'prefer', 'portbind_prefer'):
        if isinstance(r.get(k), list):
            r[k] = [s for s in r[k] if not s.endswith('/qfd_sysface_cseq_single.sv')]
    for k in ('files', 'prefer'):
        r[k] = list(dict.fromkeys(r.get(k, []) + extra))
    if r.get('map_file'):
        r['map_file'] = os.path.relpath((recipe.parent / r['map_file']).resolve(), out)
    r['base'] = os.path.relpath(ROOT, out)
    target = out / (recipe.stem + '.cseqrom.json')
    target.write_text(json.dumps(r, indent=2) + '\n')
    rec = dict(schema='opentallas.qc-cseq-image-rom.v1', recipe=rel(target), source_recipe=rel(recipe),
               source_image_sha256=hashlib.sha256(image.read_bytes()).hexdigest(), token_period=S.extract(image.read_text())['PERIOD'],
               macro='ot_rom_64x64_m2', macro_instance='u_cseq.u_image', macro_size_um=[12.312, 9.192],
               content=rel(out / 'content' / c['manifest']), viamap_sha256=c['viamap_sha256'],
               face_rom_sha256=hashlib.sha256(face_rom.read_bytes()).hexdigest(),
               simulation=f"+OT_ROM_DIR={rel(out / 'content')} with ot_rom_64x64_m2.v instead of the black box")
    if t_gap_ext:
        rec['face_t_gap_bits'] = 14 + t_gap_ext
    (out / 'integration.json').write_text(json.dumps(rec, indent=2) + '\n')
    return rec


if __name__ == '__main__':
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    for n in ('recipe', 'image', 'face_rom', 'out'):
        a.add_argument(n, type=Path)
    a.add_argument('--t-gap-ext', type=int, choices=S.F.T_GAP_EXT, default=0, help='as given to sys_face_image.py: 3 only for a face built with mk_glue_gap.py')
    q = a.parse_args()
    print(json.dumps(install(q.recipe, q.image, q.face_rom, q.out, q.t_gap_ext), indent=2))
