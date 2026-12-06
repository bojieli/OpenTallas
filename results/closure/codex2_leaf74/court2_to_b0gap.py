#!/usr/bin/env python3
"""LEAF-VP b0gap arm: SRAM b0 to the VP driver side of vn_b on a PRIVATE t74 kit copy (argv: kitdir wbits.json).
vn_b down 69.12; b0 into the widened vn_b|vn_a gap; clock tap pins, landing / station banks re-seated."""
import re, sys, json, shutil, os
K = sys.argv[1]; WB = set(json.load(open(sys.argv[2]))); log = []
VB = 'u_bound.u_u_lf4_u_vn_u_b'; B0 = 'u_bound.u_u_lf4_u_vp_u_b0'
NEW = {VB: (622.212, 77.796), B0: (799.308, 307.788)}
def rd(f): return open(os.path.join(K, f)).read()
def wr(f, s):
    p = os.path.join(K, f)
    if not os.path.exists(p + '.court2'): shutil.copy2(p, p + '.court2')
    open(p, 'w').write(s)
def fm(v): return ('%.4f' % v).rstrip('0').rstrip('.')
# footprints + 2 um halo
VBF = (620.2, 75.8, 980.6, 252.6); B0F = (797.3, 305.8, 970.7, 339.0)
def inside(x, y, f): return f[0] < x < f[2] and f[1] < y < f[3]
def remap(x, y):
    if inside(x, y, VBF):
        if y >= 128: ny = y - 69.12
        elif y >= 104: ny = y - 86.4
        else: ny = y - 60.48
        while ny > 74.5: ny -= 4.32
        return x, ny
    if inside(x, y, B0F): return x, y - 43.2
    return x, y
# 1 macros
s = rd('macro_place.tcl')
for inst, (x, y) in NEW.items():
    pat = r'(-macro_name \{%s\} -location )\{([\d.]+) ([\d.]+)\}' % re.escape(inst)
    m = re.search(pat, s); assert m
    s = re.sub(pat, lambda m: '%s{%.4f %.4f}' % (m.group(1), x, y), s)
    log.append('macro %s (%s %s) -> (%.4f %.4f)' % (inst, m.group(2), m.group(3), x, y))
wr('macro_place.tcl', s)
# 2 clock tap pins
io = rd('io.tcl')
for pin, ny in (('clk_c2', 164.256), ('clk_t2', 49.184), ('clk_t101', 275.424), ('clk_t103', 275.424), ('clk_t104', 275.424)):
    pat = r'(-pin_name %s -layer M7 -location )\{([\d.]+) ([\d.]+)\}' % pin
    m = re.search(pat, io); assert m, pin
    io = re.sub(pat, lambda m: '%s{%s %.4f}' % (m.group(1), m.group(2), ny), io)
    log.append('clk tap pin %s y %s -> %.4f' % (pin, m.group(3), ny))
wr('io.tcl', io)
px = {int(m.group(1)): float(m.group(2)) for m in re.finditer(r'-pin_name \{leafdn_i0\[(\d+)\]\} -layer \S+ -location \{([\d.]+) ', io)}
# 3 istations
L = rd('istations.tcl').split('\n')
li = [i for i, l in enumerate(L) if l.startswith('is_packed_exact_banks {u_lpad_leafdn_i0}')][0]
head = L[li][:L[li].index('{{{')]; tail = L[li][L[li].rindex('}}}') + 3:]
NB = 596
order = sorted(range(595), key=lambda k: px.get(k, 1e9)) + [595]
rank = {k: i for i, k in enumerate(order)}
def block(x0, y0, cols, pitch, rowstep, i):
    return (x0 + (i // 13 % cols) * pitch + 0.0, y0 + (i % 13) * rowstep)
r_sites = [None] * NB; q_sites = [None] * NB; wi = 0
for k in range(NB):
    i = rank[k]
    r_sites[k] = block(745.2, 30.24, 46, 2.808, 0.81, i)
    if k in WB:
        q_sites[k] = (594.0 + (wi // 13) * 2.808, 400.14 + (wi % 13) * 0.81); wi += 1
    else:
        q_sites[k] = block(800.064, 262.44, 46, 2.808, 0.81, i)
for nm, S in (('r', r_sites), ('q', q_sites)):
    assert len(set(S)) == NB, nm
    for x, y in S:
        assert abs(round((x - 4.32) / 0.054) - (x - 4.32) / 0.054) < 1e-6 and abs(round((y - 4.32) / 0.27) - (y - 4.32) / 0.27) < 1e-6, (nm, x, y)
        assert not inside(x, y, VBF) and not inside(x, y, B0F)
L[li] = head + '{' + ' '.join('{' + ' '.join('{%s %s}' % (fm(x), fm(y)) for x, y in S) + '}' for S in (r_sites, q_sites)) + '}' + tail
log.append('lpad bank: r 596 sites x 745.2-871.6 y 30.24-39.96 by port order; q %d sites west block (vs bits), %d in the gap below b0 x 800-929 y 262.4-272.2' % (wi, NB - wi))
ii = [i for i, l in enumerate(L) if l.startswith('is_exact_bank {u_ist_leafup_o0_0}')][0]
n_p = n_lo = 0
def ist(m):
    global n_p, n_lo
    x, y = float(m.group(1)), float(m.group(2))
    if not inside(x, y, VBF): return m.group(0)
    if x < 700:
        n_p += 1; return '{%s %s}' % (fm(x), fm(y - 69.12))
    i = n_lo; n_lo += 1
    return '{%s %s}' % (fm(986.04 + (i // 17) * 2.808), fm(85.32 + (i % 17) * 0.81))
L[ii] = re.sub(r'\{([\d.]+) ([\d.]+)\}', ist, L[ii])
log.append('ist_leafup_o0_0 bank: %d sites rode with vn_b (-69.12), %d lo_d sites to the south-east block x 986-1028 y 85.3-98.3' % (n_p, n_lo))
n_pt = 0
def pt(m):
    global n_pt
    x, y = float(m.group(1)), float(m.group(2)); nx, ny = remap(x, y)
    if (nx, ny) == (x, y): return m.group(0)
    n_pt += 1; return '{%s %s}' % (fm(nx), fm(ny))
for i, l in enumerate(L):
    if i in (li, ii): continue
    L[i] = re.sub(r'\{(\d+\.?\d*) (\d+\.?\d*)\}', pt, l)
log.append('istations other points remapped out of the new footprints: %d' % n_pt)
wr('istations.tcl', '\n'.join(L))
# 4 landing rectangles
lp = rd('landing_placement.tcl'); n_r = 0
def rect(m):
    global n_r
    a = [float(m.group(k)) for k in range(1, 5)]
    cx, cy = (a[0] + a[2]) / 2, (a[1] + a[3]) / 2; nx, ny = remap(cx, cy)
    if (nx, ny) == (cx, cy): return m.group(0)
    n_r += 1; d = ny - cy
    return '{%.5f %.5f %.5f %.5f}' % (a[0], a[1] + d, a[2], a[3] + d)
lp = re.sub(r'\{(\d+\.\d+) (\d+\.\d+) (\d+\.\d+) (\d+\.\d+)\}', rect, lp)
n_pt = 0
lp = re.sub(r'\{(\d+\.?\d*) (\d+\.?\d*)\}', pt, lp)
log.append('landing_placement: %d rectangles, %d points remapped' % (n_r, n_pt))
wr('landing_placement.tcl', lp)
# 5 stage balancer report-only (declared A/B key): plan seats hold
c = rd('config.mk'); assert 'export OT_STAGEBAL = move' in c
wr('config.mk', c.replace('export OT_STAGEBAL = move', 'export OT_STAGEBAL = report'))
d = json.load(open(os.path.join(K, 'kit_env_provenance.json')))
d['ab']['keys'] = sorted(set(d['ab']['keys']) | {'OT_STAGEBAL'})
d['ab']['why'] += ' | LEAF-VP 12-05 b0gap arm: b0 to the VP driver side of vn_b, OT_STAGEBAL=report'
d['config_ot']['OT_STAGEBAL'] = 'report'
json.dump(d, open(os.path.join(K, 'kit_env_provenance.json'), 'w'), indent=1)
open(os.path.join(K, 'court3_changes.log'), 'w').write('\n'.join(log) + '\n')
print('\n'.join(log))
