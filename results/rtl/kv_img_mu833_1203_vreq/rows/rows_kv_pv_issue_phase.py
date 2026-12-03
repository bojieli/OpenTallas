#!/usr/bin/env python3
"""KV-BOOT 12-03: DQ <= 15 on the PV request ports by a static issue phase in the two PV request issuers (hub_C pvS / pvN
u_ctl) instead of 179 pad stages (2685 flops).  Phases = the pad stages of the boot image of record (vport_dq_pads.json,
RL 225; PAIR 0 = pvS = WS0..3 ES0..3, PAIR 1 = pvN = WN0..3 EN0..3; bench rtl/test/kv_vrow_phase, same vectors).
Needs the VREQ atomicity row first (the image is compiled on that bind).  The opt-in leaves are copied into the tree."""
import json
import shutil
import sys
from pathlib import Path

PHASES = {0: ('pvS__u_ctl', [3, 9, 0, 29, 0, 13, 0, 22]), 1: ('pvN__u_ctl', [12, 9, 9, 28, 10, 13, 0, 22])}
OLD, NEW = 'ot_qwen_tp8_pv_wide_ctl_tbf_p', 'ot_qwen_tp8_pv_wide_ctl_tbf_p_phase'
FILES = ('rtl/hdc/nearhbm/ot_qwen_tp8_pv_wide_ctl_tbf_vrow_phase.sv',
         'rtl/qwen_sys/kv_plan_leaves_1023/ot_qwen_tp8_pv_wide_ctl_tbf_p_phase.sv')

source, destination, receipt = map(Path, sys.argv[1:4])
here = Path(__file__).resolve().parent
plan = json.loads(source.read_text())
tree = destination.resolve()
while not (tree / 'rtl/hdc/nearhbm/ot_qwen_tp8_pv_wide_ctl_tbf.sv').exists():
    if tree == tree.parent:
        raise SystemExit('no die tree above the destination plan')
    tree = tree.parent
for rel in FILES:
    src, dst = here / Path(rel).name, tree / rel
    if dst.exists() and dst.read_bytes() != src.read_bytes():
        raise SystemExit(f'{rel} exists with other content')
    if not dst.exists():
        shutil.copyfile(src, dst)
contents = {c['inst']: c for c in plan['partition_types']['kv3_hub_C']['contents']}
rows = []
for pair, (inst, ph) in PHASES.items():
    c = contents[inst]
    if c['module'] != OLD or c['params'].get('PAIR_ID') != f"1'b{pair}":
        raise SystemExit(f'{inst}: not the stock issuer leaf of pair {pair}: {c["module"]} {c.get("params")}')
    word = sum(d << (5 * i) for i, d in enumerate(ph))
    c['module'] = NEW
    c['params'].update(ISSUE_PHASE=f"40'h{word:010x}", MAX_PHASE=f"5'd{max(ph)}")
    c['note'] += ' | KV-BOOT 12-03 static issue phase per V request port (boot image F5 on the VREQ bind)'
    rows.append(dict(inst=inst, pair=pair, phases=ph, params=c['params']))
assert sum(sum(p) for _, p in PHASES.values()) == 179
destination.write_text(json.dumps(plan, separators=(',', ':')) + '\n')
receipt.write_text(json.dumps(dict(pad_stages_replaced=179, pad_flops_avoided=2685, RL_delta=0, issuers=rows), indent=2) + '\n')
