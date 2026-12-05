#!/usr/bin/env python3
"""KV-PUB-R9 12-04: content-only row.  Installs (1) the R5f boot image compiled with OT_KV_LD_PER_GROUP=1 (landing LD = 2 + D per
group, main 16d39bfb0c4) under boot_v36/image_r5f_ld_1204 and (2) the KV calendar ROM content cal_pair_onet_1203 at the controller's
default VIAMAP path (main 18faa37b105).  Plan, netlist, LEF and Liberty are unchanged: the plan is copied byte-for-byte."""
import json, shutil, sys
from pathlib import Path
source, destination, receipt = map(Path, sys.argv[1:4])
here = Path(__file__).resolve().parent
Q = 'physical/die_plan/qwen_kvsys'
tree = next((t for t in (destination.resolve().parents[1] / 'tree', *destination.resolve().parents) if (t / Q / 'boot_v36').is_dir()), None)
if tree is None:
    raise SystemExit('no die tree beside or above the destination plan')
put = []
for srcdir, rel in ((here / 'image_r5f_ld_1204', Q + '/boot_v36/image_r5f_ld_1204'),
                    (here / 'dcal', Q + '/dcal_rom/bind/position2144b19/content')):
    for f in sorted(srcdir.iterdir()):
        dst = tree / rel / f.name
        if dst.exists() and dst.read_bytes() != f.read_bytes():
            raise SystemExit(f'{dst} exists with other content')
        if not dst.exists():
            d = dst.parent
            d.mkdir(parents=True, exist_ok=True)
            if not d.stat().st_mode & 0o200:
                d.chmod(d.stat().st_mode | 0o200)
            shutil.copyfile(f, dst)
        put.append(rel + '/' + f.name)
destination.write_bytes(source.read_bytes())
receipt.write_text(json.dumps({'row': 'rows_kv_ldimg', 'installed': put, 'plan_changed': False}, indent=1) + '\n')
