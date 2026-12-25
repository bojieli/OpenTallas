#!/usr/bin/env python3
"""pcsplit_ld_prep.py OUT: write the sources and boot words for tb_kv_pcsplit_ld.sv (run_pcsplit_ld.sh calls it).

OUT/cores.sv   the bound split cores qkd_kvs_pcc + qkd_kvs_pcf and their head forms, with every module they use.  The two
               forms hold different modules under the same names, so each name gets the suffix of its form (__n / __h).
OUT/lib.sv     the modules the rest of the bench uses, taken from rtl/ (one definition each).
OUT/g<N>/      boot words of landing group N of the committed KV image: land, front, pc0..pc3."""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
CORES = ROOT / 'results/kv_host_regen_1/rtl_rf3'
IMAGE = ROOT / 'results/rtl/kv_boot_r5f_1203'
DIE = 'rtl/qwen_sys/static_kv_die_20261017/'
TILES = DIE + 'qkd_kvs_tiles_hroot_ff_k_hl_mu_ba_n32_pj_nc32.sv'
NATIVE = 'physical/die_plan/qwen_kvsys/bind/kv45/group_r2c_native.sv'
DIRS = ('rtl/qwen_sys/static_kv_20261014', 'rtl/qwen_sys/static_embedding_20261014', 'rtl/lib', 'rtl/common',
        'rtl/qwen_sys/split_20261014', 'rtl/qwen_sys/host_20261013', 'rtl/qwen_sys/mu_qwen_20261018', 'rtl/qwen_sys/q5_20261009', 'rtl/qwen_sys/kv_die_20261009')
ORDER = (4, 5, 0, 1, 2, 3, 6, 7)          # kv_static_die.ORDER: group g holds PCs 4 * ORDER.index(g) + q
WORD = re.compile(r'\b[A-Za-z_]\w*\b')
MOD = re.compile(r'(?:\(\*[^)]*\*\)\s*)?\bmodule\s+(\w+).*?\bendmodule\b', re.S)


def modules(path):
    text = re.sub(r'/\*.*?\*/|//[^\n]*', '', path.read_text(), flags=re.S)
    return {m[1]: m[0] for m in MOD.finditer(text)}


def closure(defs, tops):
    out, todo = {}, list(tops)
    while todo:
        n = todo.pop()
        if n in out or n not in defs:
            continue
        out[n] = defs[n]
        todo += set(WORD.findall(defs[n])) - set(out)
    return out


def core(form, pcc, pcf):
    defs = {}
    for d in (pcf, pcc):                  # pcc last: its own copy of a shared file wins
        for f in sorted((CORES / d).glob('*.sv')):
            defs.update(modules(f))
    for n in (pcf,):
        defs.update(modules(CORES / pcf / (pcf + '.sv')))
    use = closure(defs, (pcc, pcf))
    for n in (pcc, pcf):
        if n not in use:
            raise SystemExit(f'pcsplit_ld_prep: no module {n}')
    return '\n'.join(WORD.sub(lambda m: m[0] + form if m[0] in use else m[0], t) for t in use.values())


def main(out):
    out.mkdir(parents=True, exist_ok=True)
    head = '`timescale 1ns/1ps\n'
    (out / 'cores.sv').write_text(head + core('__n', 'qkd_kvs_pcc', 'qkd_kvs_pcf') + '\n' +
                                  core('__h', 'qkd_kvs_pcc_h_head_p', 'qkd_kvs_pcf_h_head_p') + '\n')
    defs = {}
    for d in reversed(DIRS):
        for f in sorted((ROOT / d).glob('*.sv')):
            defs.update(modules(f))
    fixed = {**modules(ROOT / TILES), **modules(ROOT / NATIVE)}
    defs.update(fixed)
    skip = set(fixed) | {'qkd_kv_landing_cal'}      # compiled from their own files (the bench swaps them)
    need = closure(defs, ('qkd_kvs_grp_r2c', 'qkd_kvs_grp_h_r2c', 'qkd_kvs_pc'))
    (out / 'lib.sv').write_text(head + '\n'.join(t for n, t in need.items() if n not in skip) + '\n')
    words = {t: (IMAGE / f'target{t}.hex').read_text().split() for t in range(4, 10)}
    for index in range(32):
        stack, g = divmod(index, 8)
        d = out / f'g{index}'
        d.mkdir(exist_ok=True)
        (d / 'land.hex').write_text('\n'.join(words[4][6 * index:6 * index + 6]) + '\n')
        (d / 'front.hex').write_text('\n'.join(words[5][6 * index:6 * index + 6]) + '\n')
        for q in range(4):
            pc = 4 * ORDER.index(g) + q
            (d / f'pc{q}.hex').write_text('\n'.join(words[6 + stack][32 * pc:32 * pc + 32]) + '\n')


if __name__ == '__main__':
    main(Path(sys.argv[1]))
