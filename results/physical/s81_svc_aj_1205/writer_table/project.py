"""Replace the four audited S81 high t1 live-value table instances during kit assembly."""
import argparse
import hashlib
import re
from pathlib import Path

MASTER = 'ot_bind_native_7702d610c3e75ce31e14a72e'
LEAF_SHA = '6626dc3acb2c0954694c6ec77ece86b71f154caceb7c5a00c96bf4c87fcd12b1'


def project(row, leaf):
    if hashlib.sha256(leaf.read_bytes()).hexdigest() != LEAF_SHA:
        raise ValueError('original bank writer definition differs from the tested leaf')
    if 'aj_writer_table' in row:
        raise ValueError('writer table overlay already present')
    pattern = rf'(?m)^(\s*){MASTER} (g_u_rsv_u_att_u_a_u_land_mem_g_bank_([0-3])_writer) (\([^;]+\);)$'
    sites = list(re.finditer(pattern, row))
    if sorted(m[3] for m in sites) != list('0123'):
        raise ValueError('expected one landed writer per bank')
    if any('.WR_CLK({clk, clk, clk})' not in m[4] for m in sites):
        raise ValueError('writer ports do not share the row clock')
    new = re.sub(pattern, r'\g<1>aj_writer_table \g<2> \g<4>', row)
    return new + '\n' + Path(__file__).with_name('writer_table.sv').read_text()


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input', type=Path)
    parser.add_argument('leaf', type=Path)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    if args.output.resolve() in (args.input.resolve(), args.leaf.resolve()):
        parser.error('supply a separate output')
    with args.output.open('x') as out:
        out.write(project(args.input.read_text(), args.leaf))
