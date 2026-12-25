#!/usr/bin/env python3
"""P-N59-LAND-CONST-DRIFT (QC-R3-N59 11-29): ONE source for the native59 dr_o landing edge count (LAND_EDGES).

The die binds the LAND_EDGES default of its native59 master: qfd_native59_dv_headprep_obs1 (532, measured W5..E5 return
chain, QC-GLUE-IMAGES) when OT_QWEN_STATUS_OBS=1 (tools/qwen_split/die_params.py NATIVE_MASTER), else
qfd_native59_dv_headprep / qfd_native59_dv_service (8).  The compilers that emit images from that count
(qc_prog_roms.py -> sys_face_cfg ROM, layer_compile.py sys_face_events, xdie_exchange_cal.py bench calendar) used a
hand-copied 8, so a bare run emitted the old 8-landing image (functionally wrong for the 532 die).  They now read the
count from the RTL of the master they target; an explicit --n59-land-edges still overrides."""
import os
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
_RE = re.compile(r'\bLAND_EDGES\s*=\s*(\d+)')


def master_land_edges(master, root=ROOT):
    """LAND_EDGES default of rtl/qwen_split/<master>.sv (first `LAND_EDGES=<n>` in the parameter list)."""
    p = Path(root) / 'rtl' / 'qwen_split' / (master + '.sv')
    for line in p.read_text().splitlines():
        code = line.split('//')[0]
        if 'parameter' in code or 'LAND_EDGES=' in code.replace(' ', ''):
            m = _RE.search(code)
            if m:
                return int(m.group(1))
    raise ValueError(f'{p}: no LAND_EDGES default found')


def die_master(env=None):
    env = os.environ if env is None else env
    return 'qfd_native59_dv_headprep_obs1' if env.get('OT_QWEN_STATUS_OBS', '0') == '1' else 'qfd_native59_dv_headprep'


def die_land_edges(env=None, root=ROOT):
    """The count the die binds for the master selected by OT_QWEN_STATUS_OBS (as die_params.NATIVE_MASTER)."""
    return master_land_edges(die_master(env), root)
