#!/usr/bin/env python3
"""HEAD-FULL-DIE/FUNC: die-level token vehicle on the live W14a landed HEAD die top (plan 24ed59fea755).
  mk_die.py O        (O = run root holding wt/ T/ gen24/ tb5/)
Writes O/die/{stubs.sv, ctl_core_drv.sv, bstub_<LB>.sv via mkbstub, tb.sv, die.f, cal/...}.
Die netlist = tb5/rtl (== gen24 W14a landed RTL + START raw export ports; 0 pin diffs) + START v5 tree (tb5/top.sv).
Substitutions: ctl leaf -> driver; serdes/mesh/host/lep leaves -> header stubs; tile bundle -> measured view except one real tile."""
import re, subprocess, sys
from pathlib import Path
O = Path(sys.argv[1]).resolve(); T = O / 'T'; B = O / 'tb5'; W = O / 'wt'; D = O / 'die'; D.mkdir(exist_ok=True)
RT = T / 'rtl/dsrom_sys/s81_head'
def header(f, name):
    t = re.sub(r'//[^\n]*', lambda x: ' ' * len(x.group(0)), Path(f).read_text())
    m = re.search(r'\bmodule\s+' + name + r'\b', t); assert m, name
    i, d = m.end(), 0
    while not (t[i] == ';' and d == 0):
        d += t[i] == '('; d -= t[i] == ')'; i += 1
    return t[m.start():i + 1]
mods = {'ot_s81hd_serdes_link_ls': 'ot_s81hd_serdes_link_ls.sv', 'ot_s81hd_mesh_ep_core': 'ot_s81hd_mesh_ep_core.sv',
        'ot_s81hd_host_e_core': 'ot_s81hd_host_e_core.sv', 'ot_s81hd_host_w_core': 'ot_s81hd_host_w_core.sv',
        'ot_s81hd_lep0N_noidx_hubc': 'ot_s81hd_lep0N_rgnl.sv', 'ot_s81hd_lep0N_rgnl': 'ot_s81hd_lep0N_rgnl.sv',
        'ot_s81hd_lep0N_io': 'ot_s81hd_lep0N_parts.sv', 'ot_s81hd_lep0N_rgn': 'ot_s81hd_lep0N_parts.sv'}
s = ['`timescale 1ps/1ps', '// off-path leaves: header-only stubs (outputs 0)']
for n, f in mods.items():
    s += [header(RT / f, n), 'endmodule', '']
(D / 'stubs.sv').write_text('\n'.join(s) + '\n')
drv = (W / 'results/token_pass/head_die_spine_1027/src/ctl_core_drv.sv').read_text()
old = 'module ot_s81hd_ctl_core #(parameter integer SK=11,parameter integer MUT_DRAFT_EARLY=0)('
assert drv.count(old) == 1
drv = drv.replace(old, 'module ot_s81hd_ctl_core #(parameter integer SK=11,parameter integer MUT_DRAFT_EARLY=0,parameter integer SRAM_RAW_CAPTURE=0,parameter integer CTL_PRE=0,parameter integer CTL_WINDOW_PRE=0)(')
drv = drv.replace('`timescale 1ns/1ps', '`timescale 1ps/1ps')
(D / 'ctl_core_drv.sv').write_text(drv)
# bench top: the transport bench's tb (same clocks at planned phases, same START tree top); PMA tied by its word() source
tb = (B / 'b/tb.sv').read_text()
old = 'if (cyc == 4000) $finish;'
assert tb.count(old) == 1
tb = tb.replace(old, 'if (cyc == maxc) $finish;').replace('integer cyc = 0;', 'integer cyc = 0; integer maxc; initial if (!$value$plusargs("MAXC=%d", maxc)) maxc = 24000;')
(D / 'tb.sv').write_text(tb)
(D / 'ot_tb_pkg.sv').write_text((B / 'b/ot_tb_pkg.sv').read_text())
# one real tile (the winning tile) on released ROM images: type copies tile_p_real -> tile_native_real -> bundle_native_real
REAL = sys.argv[2] if len(sys.argv) > 2 else 'tE3b4'
top = (B / 'top.sv').read_text()
pat = r'(?m)^(\s+)ot_s81hd_tile_p( #\([^\n]*\))? %s \(' % REAL
top, n = re.subn(pat, r'\1ot_s81hd_tile_p_real\2 %s (' % REAL, top); assert n == 1, n
(D / 's81_head_top.sv').write_text(top)
def clone(path, name, subs, cut=None):
    t = Path(path).read_text()
    if cut: t = t[:t.index(cut)]
    assert len(re.findall(r'\bmodule\s+%s\b' % name, t)) == 1, name
    t = re.sub(r'\b(module\s+)%s\b' % name, r'\g<1>%s_real' % name, t)
    t = re.sub(r'(endmodule\s*:\s*)%s\b' % name, r'\g<1>%s_real' % name, t)
    for a, b in subs:
        t, k = re.subn(r'(?m)^(\s*)%s(\s+#\()' % a, r'\g<1>%s\2' % b, t); assert k >= 1, a
    return t
(D / 'tile_p_real.sv').write_text(clone(B / 'rtl/ot_s81hd_tile_p.sv', 'ot_s81hd_tile_p', [('ot_s81hd_tile_native', 'ot_s81hd_tile_native_real')]))
(D / 'tile_native_real.sv').write_text(clone(RT / 'ot_s81hd_tile_native.sv', 'ot_s81hd_tile_native', [('ot_s81hd_bundle_native', 'ot_s81hd_bundle_native_real')]))
(D / 'bundle_native_real.sv').write_text(clone(RT / 'ot_s81hd_bundle_native.sv', 'ot_s81hd_bundle_native', [], cut='module ot_s81hd_kreg '))
print('MKDIE ok real tile', REAL)
