#!/usr/bin/env python3
"""The hi slices are built from copies of the service sources (s81_svc_r5_hi4_sources/).  Refuse a copy that differs from its original.

A copy may differ in exactly two things: its own `define line(s) at the top, and the suffix _j7_hi4 on module names.
Everything from the first line of the original to the end of the copied module must be the same text, comments included.
"""
import argparse
import re
import sys
from pathlib import Path

RS, HI = 'rtl/dsrom_sys/s81_dv/svc_rs/', 's81_svc_r5_hi4_sources/'
# (original, module, copy, the only `define lines the copy may add)
COPIES = [(RS + 'dsdv_svc_att.sv', 'dsdv_svc_att', HI + 'dsdv_svc_att_j7_hi4.sv', {'`define OT_SVC_ATT_LAND_SRAM'}),
          (RS + 'dsdv_svc_rs.sv', 'dsdv_svc_rs_c', HI + 'dsdv_svc_rs_c_j7_hi4.sv', {'`define OT_SVC_ATTCUT'})]


def upto_module_end(text, module, path):
    """text up to and including the endmodule of `module`"""
    m = re.search(rf'^module {re.escape(module)}\b', text, re.M)
    if not m:
        raise ValueError(f'{path}: module {module} not found')
    e = re.search(r'^endmodule\b', text[m.start():], re.M)
    if not e:
        raise ValueError(f'{path}: module {module} has no endmodule')
    return text[:m.start() + e.end()]


def differences(root):
    out = []
    for src, module, copy, own in COPIES:
        s, c = (Path(root) / src).read_text(), (Path(root) / copy).read_text()
        lines = c.split('\n')
        while lines and lines[0] in own:
            lines.pop(0)
        a = upto_module_end(s, module, src).split('\n')
        b = upto_module_end('\n'.join(lines), module + '_j7_hi4', copy).replace('_j7_hi4', '').split('\n')
        if a != b:
            n = next((i for i, (x, y) in enumerate(zip(a, b)) if x != y), min(len(a), len(b)))
            out.append(f'{copy} differs from {src} ({module}) at line {n + 1} of the original: '
                       f'{(a[n] if n < len(a) else "<end>").strip()[:100]!r} / {(b[n] if n < len(b) else "<end>").strip()[:100]!r}')
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--root', default=Path(__file__).resolve().parents[3])
    d = differences(ap.parse_args().root)
    print('\n'.join(d) if d else f'BODY_COPIES OK: {len(COPIES)} copies equal their originals')
    return 1 if d else 0


if __name__ == '__main__':
    sys.exit(main())
