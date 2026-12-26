#!/usr/bin/env python3
"""ctx_prep.py src OUT       sources of tb_kv_context.sv: OUT/new = rf5 cores, OUT/old = the cores before them, OUT/lib.sv
ctx_prep.py words OUT GROUP LEAD VG SHIFT K_GAP CTX V_GAP      CTX 1 = rf5 cores, 0 = the cores before them
                          boot words of landing group GROUP (0..31): PC programmes from the compiler (kv_static_programme.pc_programme)
LEAD = kgo - ctrl_go, VG = vgo - kgo, SHIFT = how much later (+) or earlier (-) the whole group runs, in core cycles."""
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path[:0] = [str(ROOT / 'tools/qwen_kv_die/ld_bench'), str(ROOT), str(ROOT / 'tools'), str(ROOT / 'tools/qwen_kv_die')]
REGEN = ROOT / 'results/kv_host_regen_1'
K_EDGE, V_EDGE = 148, 149          # first K / V read after kgo / vgo at shift 0 with 3 + 3 stages (kv_static_programme)


def core(P, folder, top, form):
    """one core with every module it uses, each from the core's own folder as in synthesis (pcc and pcf hold different modules of
    one name); the top gets the suffix __<form>, its children __<form>c or __<form>f"""
    defs = {}
    for f in sorted((folder / top).glob('*.sv')):
        defs.update(P.modules(f))
    use = P.closure(defs, (top,))
    if top not in use:
        raise SystemExit(f'ctx_prep: no module {top}')
    child = f'__{form}{top.split("_")[2][-1]}'
    name = {n: n + (f'__{form}' if n == top else child) for n in use}
    return '\n'.join(P.WORD.sub(lambda m: name.get(m[0], m[0]), t) for t in use.values()) + '\n'


def src(out):
    import pcsplit_ld_prep as P
    out.mkdir(parents=True, exist_ok=True)
    for kind, folder in dict(new=dict(pcc='rtl_rf5', pcf='rtl_rf5'), old=dict(pcc='rtl_rf4', pcf='rtl_rf3')).items():
        (out / f'{kind}.sv').write_text('`timescale 1ns/1ps\n' + ''.join(
            core(P, REGEN / folder[p], f'qkd_kvs_{p}{head}', form) for form, head in (('n', ''), ('h', '_h_head_p')) for p in ('pcc', 'pcf')))
    defs = {}
    for d in reversed(P.DIRS):
        for f in sorted((ROOT / d).glob('*.sv')):
            defs.update(P.modules(f))
    fixed = {**P.modules(ROOT / P.TILES.replace('nc32.sv', 'nc32_ldx.sv')), **P.modules(ROOT / P.NATIVE)}
    defs.update(fixed)
    need = P.closure(defs, ('qkd_kvs_grp_r2c', 'qkd_kvs_grp_h_r2c'))
    (out / 'lib.sv').write_text('`timescale 1ns/1ps\n' + '\n'.join(t for n, t in need.items() if n not in fixed and n != 'qkd_kv_landing_cal') + '\n')


def words(out, group, lead, vg, shift, gap, ctx, vgap):
    os.environ.update(OT_KV_CONTROLLER_CORE='1', OT_KV_PCC_RF4='1', OT_KV_PCC_CTX=str(ctx), OT_KV_CTRL_LEAD=str(lead))
    import kv_static_programme as K
    stack, g = divmod(group, 8)
    runs = lambda g_: [i + i // 8 * g_ for i in range(256)]
    z = K.pc_programme(runs(gap), runs(vgap), K_EDGE + lead + shift, V_EDGE + vg + lead + shift, (stack, g) if ctx else None)[0]
    lo_hi = [w & ((1 << 64) - 1) for w in z['words']] + [w >> 64 for w in z['words']]
    out.mkdir(parents=True, exist_ok=True)
    for q in range(4):
        (out / f'pc{q}.hex').write_text('\n'.join(f'{w:016x}' for w in lo_hi) + '\n')
    face = [stack << 3 | g, 0x272, 0, 0, 0x608, vgap << 9 | 8]      # words 2..4 are set by the bench (+H0 +LD +RC +KG)
    for n in ('land', 'front'):
        (out / f'{n}.hex').write_text('\n'.join(f'{w:016x}' for w in face) + '\n')


if __name__ == '__main__':
    a = sys.argv
    if a[1] == 'src':
        src(Path(a[2]).resolve())
    else:
        words(Path(a[2]), *map(int, a[3:10]))
