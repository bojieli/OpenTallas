#!/usr/bin/env python3
"""FUNC: prepare W14a die vehicle inputs on the build host.  prep.py O LB"""
import json, re, subprocess, sys, struct
from pathlib import Path
import numpy as np
O = Path(sys.argv[1]).resolve(); LB = int(sys.argv[2]); D = O/'die'; T = O/'T'; W = O/'wt'; B = O/'tb5'
z = np.load('/srv/opentallas-scratch2/claude/l0-fixtures/regen_ref/ctx1048576_head.npz'); lg = np.asarray(z['logits'], dtype=np.float32)
plan = json.loads((W/'physical/die_plan/s81_head/die_plan.json').read_text())   # tile straps == live W14a (264, checked)
tiles = {}; per = []
for p in plan['partitions']:
    if p['type'] != 'hd_tile': continue
    r0, ten = p['id_straps']['strap_row0'], p['id_straps']['strap_ten']
    if not ten: continue
    s = lg[r0:r0+128]; k = int(np.argmax(s)); bits = '%08x' % struct.unpack('<I', s[k:k+1].tobytes())[0]
    tiles[p['name']] = dict(row0=r0, row=r0+k, bits=bits); per.append(dict(tile=p['name'], row=r0+k, bits=bits, go_to_result=8429))
D.mkdir(exist_ok=True)
(D/'golden.json').write_text(json.dumps(dict(tiles=tiles), indent=1)); (D/'per_tile.json').write_text(json.dumps(per))
best = max(tiles.items(), key=lambda kv: (np.frombuffer(bytes.fromhex(kv[1]['bits'])[::-1], np.float32)[0], -kv[1]['row']))
rk = lg[:32384]; print('tiles', len(tiles), 'rank0 argmax', best, 'global argmax', int(np.argmax(lg)), 'rank0 direct', int(np.argmax(rk)))
if not (D/'img_sk11').exists():
    subprocess.run(['python3', str(W/'tools/s81_head/hd_reskew_images.py'), str(W/'results/rtl/s81_head_tile_1021/img'), str(D/'img_sk11'), '--from', '8', '--to', '11'], check=True, cwd=W)
subprocess.run(['python3', str(O/'mk_die.py'), str(O), best[0]], check=True)
subprocess.run(['python3', str(W/'results/token_pass/head_die_spine_1027/src/mkbstub.py'), str(T), str(D/'golden.json'), str(D/'per_tile.json'), str(D/'bstub.sv'), str(LB)], check=True)
RT = T/'rtl/dsrom_sys/s81_head'
base = ['+define+OT_COLL_NATIVE32', '+define+OT_COLL_NATIVE32_OFF'] + [f'+incdir+{T/x}' for x in ('physical/asap7_memory_macros_v2/ot_rom_4096x274_m8', 'rtl/common', 'rtl/dsrom_sys/s81_head', 'rtl/hdc', 'rtl/v41rom')]
core = [T/'rtl/common/ot_prefix.sv', T/'rtl/v41rom/ot_v41_fadd.sv', T/'rtl/v41rom/ot_v41_bmul2.sv', T/'rtl/v41rom/ot_dsrom_bmul3.sv',
        T/'physical/asap7_memory_macros_v2/ot_rom_4096x274_m8/ot_rom_4096x274_m8.v', T/'rtl/hdc/ot_hdc_delay.sv', RT/'ot_s81hd_elem_cv_native.sv', RT/'ot_s81hd_elem.sv',
        D/'bstub.sv', RT/'ot_s81hd_tile_native.sv', D/'bundle_native_real.sv', D/'tile_native_real.sv', RT/'ot_s81hd_oreg.sv', B/'b/lib_ot_dp_cells.sv']
libs = [B/'b'/n for n in ('lib_ot_dp_clk_landing.sv', 'lib_ot_dp_clk_landing_ca.sv', 'lib_ot_dp_feed.sv', 'lib_ot_meso_fifo.sv')]
# cal bench
tp = (B/'rtl/ot_s81hd_tile_p.sv').read_text()
par = re.search(r'ot_s81hd_tile_native #\((.*)\) u_core \(', tp)[1]
hci = ','.join(f'.hci{i}_{n}_i({"rn" if n=="rst" else "ck"}),.hci{i}_{n}_o()' for i in range(5) for n in ('ck0','ck1','mesh','rst'))
cal = (O/'tb_cal.sv').read_text().replace('`TILE_PARAMS', '').replace('`P', '.INSTANCE("h"),'+par).replace('`HCI', hci)
(D/'tb_cal.sv').write_text(cal)
(D/'cal.f').write_text('\n'.join(base + [str(x) for x in core + libs] + [str(D/'tb_cal.sv')]) + '\n')
rtl = [f for f in sorted((B/'rtl').glob('*.sv')) if f.name not in ('s81_head_top.sv', 'ot_dp_cells.sv', 'stubs.sv')]
die = base + [str(D/'ot_tb_pkg.sv')] + [str(x) for x in core + libs + rtl] + [str(x) for x in (D/'tile_p_real.sv', RT/'ot_s81hd_spo.sv', RT/'ot_s81hd_spr.sv', D/'s81_head_top.sv', B/'start_stages.sv', D/'stubs.sv', D/'ctl_core_drv.sv', D/'tb.sv')]
(D/'die.f').write_text('\n'.join(die) + '\n')
print('PREP ok params', par)
