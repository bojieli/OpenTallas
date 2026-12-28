#!/usr/bin/env python3
"""Does the die's reset release the 16 service slices?  Simulates the real chain, from the die's reset pin to the reset registers of each slice.

    check_service_reset_chain.py DIE.v [--tree REPO] [--define NAME[=VALUE] ...] [--work NEW_FOLDER]

Built from the sources themselves, copied line by line and not retyped:
  die_rst_n -> s81b_ckrst (its generator in asbuilt_s81.py, with ot_reset_sync) -> every relay of the die source on the way to rinv_rsv_NN
  (found by walking back from its input) -> the cell the die source has there -> the slice's reset registers (dsdv_svc_rs.sv, the lines
  between `wire rs0, rn, rn_up, rn_z;` and `wire rn_att = rs0;`) and one dsfd_svc_pc connected as in the slice.
All clocks of the chain are the die clock, without skew: this checks polarity and order, not timing.
Prints for each slice the length of the chain and the type of the cell in the compiled simulation.  rc 0 only if all 16 slices are in reset
while the die is, and out of reset, with requests passing, after the die's reset is released."""
import argparse
import re
import subprocess
import sys
import tempfile
from pathlib import Path

SID = range(16)
START, END = '    wire rs0, rn, rn_up, rn_z;\n', '    wire rn_att = rs0;\n'


def stop(why):
    raise SystemExit('check_service_reset_chain: ' + why)


def chain(die):
    """-> {slice: [instance lines from the root to the cell]}; walks from the cell's input back to rst_n"""
    inst = re.compile(r'^\s*(?:wire \w+;\s*)?(\w+)\s+(?:#\([^;]*?\)\s*)?(\w+) \((\..*)\);[ \t]*(?://.*)?$', re.M)
    pins = lambda s: dict(re.findall(r'\.(\w+)\((\w+)\)', s))
    drives, cells = {}, {}
    for m in inst.finditer(die):
        master, name, conn = m.groups()
        if re.fullmatch(r'rinv_rsv_\d\d', name):
            cells[int(name[-2:])] = (master, name, pins(conn))
        elif master.startswith('dsfd_rly_1_'):
            p = pins(conn)
            if p['o'] in drives:
                stop(f'two drivers of {p["o"]}')
            drives[p['o']] = (master, name, p)
    if sorted(cells) != list(SID):
        stop(f'reset cells of slices {sorted(cells)} found, expected 0 to 15')
    out = {}
    for s, c in cells.items():
        way, net = [c], c[2]['A']
        while net != 'rst_n':
            if net not in drives or len(way) > 1000:
                stop(f'slice {s}: nothing drives {net} on the way to rst_n')
            way.append(drives[net])
            net = way[-1][2]['i']
        out[s] = way[::-1]
        port = re.search(rf'\bu_rsv_{s:02d} \(.*?\.rst\((\w+)\)', die)
        if not port or port[1] != c[2]['Y']:
            stop(f'slice {s}: its rst is not on the cell')
    return out


def bench(ways, slice_text, ckrst):
    line = lambda c: f'  {c[0]} {c[1]} ({", ".join(f".{p}({n})" for p, n in c[2].items())});'
    cells = {c[1]: c for w in ways.values() for c in w}
    nets = sorted({n for c in cells.values() for p, n in c[2].items() if p not in ('ck',)} - {'rst_n'})
    clocks = sorted({c[2]['ck'] for c in cells.values() if 'ck' in c[2]})
    v = ['`timescale 1ns/1ps', ckrst(clocks + ['rst_n']), 'module slice_reset (input wire ck, input wire rst, input wire t, output wire [7:0] y);', slice_text,
         '    wire [340:0] rq; wire qrk, qwd, qrv;',
         "    dsfd_svc_pc u_pc (.ck(ck), .rst(rst), .qrq({340'b0, t}), .rq(rq), .rk(t), .qrk(qrk), .wd(t), .qwd(qwd), .rv(t), .r_data(256'b0),",
         "        .r_tag(17'b0), .r_beat(4'b0), .qrv(qrv), .qr_data(), .qr_tag(), .qr_beat());",
         '    assign y = {rq[0], qrk, qwd, qrv, rs0, rn, rn_up, rn_z};', 'endmodule',
         'module tb;', '  reg die_clk = 0, die_rst_n = 0, t = 0; always #5 die_clk = ~die_clk;', f'  wire rst_n, {", ".join(nets + clocks)};',
         '  s81b_ckrst u_ckrst (.die_clk(die_clk), .die_rst_n(die_rst_n), .rst_n(rst_n), ' + ', '.join(f'.{c}({c})' for c in clocks) + ');']
    v += [line(c) for c in cells.values()]
    v += ['  wire [7:0] y [0:15]; integer i, k, bad_on = 0, bad_off = 0, n = 0; reg [15:0] on = 0, off = 0;']
    v += [f'  slice_reset s{s:02d} (.ck({ways[s][-2][2]["ck"]}), .rst({ways[s][-1][2]["Y"]}), .t(t), .y(y[{s}]));' for s in SID]
    depth = max(map(len, ways.values())) + 20
    v += ['  initial begin for (k = 0; k < 3; k = k + 1) begin',
          f'    die_rst_n = 0; t = 1; repeat ({depth}) @(negedge die_clk);',
          "    for (i = 0; i < 16; i = i + 1) if (y[i] !== 8'h00) on[i] = 1;",
          f'    die_rst_n = 1; t = 1; repeat ({depth}) @(negedge die_clk);',
          "    for (i = 0; i < 16; i = i + 1) if (y[i] !== 8'hff) off[i] = 1;",
          "    t = 0; repeat (20) @(negedge die_clk);",
          "    for (i = 0; i < 16; i = i + 1) if (y[i] !== 8'h0f) off[i] = 1; end",
          '    for (i = 0; i < 16; i = i + 1) $display("SLICE %0d in_reset_with_die=%0d released_with_die=%0d last=%h", i, !on[i], !off[i], y[i]);',
          '    $display("END on=%h off=%h", on, off); $finish; end', 'endmodule', '']
    return '\n'.join(v)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('die', type=Path)
    ap.add_argument('--tree', type=Path, default=Path(__file__).resolve().parents[3])
    ap.add_argument('--define', action='append', default=[])
    ap.add_argument('--work', type=Path)
    a = ap.parse_args(argv)
    sys.path.insert(0, str(a.tree / 'physical/die_plan/s81/bind'))
    from asbuilt_s81 import ckrst_module
    rs = (a.tree / 'rtl/dsrom_sys/s81_dv/svc_rs/dsdv_svc_rs.sv').read_text()
    if rs.count(START) != 1 or rs.count(END) != 1:
        stop('the reset registers of dsdv_svc_rs.sv are not where they were')
    ways = chain(a.die.read_text())
    work = a.work or Path(tempfile.mkdtemp())
    work.mkdir(parents=True, exist_ok=True)
    (work / 'chain.sv').write_text(bench(ways, rs[rs.index(START):rs.index(END)], ckrst_module))
    find = lambda m: next(p for p in sorted((a.tree / 'rtl').rglob('*.sv')) if 'test' not in p.parts and re.search(rf'^\s*module\s+{m}\b', p.read_text(errors='replace'), re.M))
    src = [work / 'chain.sv', a.tree / 'physical/die_plan/s81/bind/models/cells_used.v', *map(find, ('ot_reset_sync', 'ot_hdc_v41x_kreg')),
           a.tree / 'rtl/dsrom_sys/s81_ph/svc/dsfd_svc_pc.sv', a.tree / 'rtl/dsrom_sys/s81_glue/ot_s81_rly.sv',
           a.tree / 'rtl/dsrom_sys/s81_glue/dsfd_rly_masters_gen18.sv']
    out = work / 'chain.vvp'
    subprocess.run(['iverilog', '-g2012', '-s', 'tb', '-DOT_SVC_BCAST', *['-D' + d for d in a.define], '-o', str(out), *map(str, src)], check=True)
    built = dict(re.findall(r'\.scope module, "rinv_rsv_(\d\d)" "(\w+)"', out.read_text()))
    for s in SID:
        print(f'CHAIN {s}: {len(ways[s]) - 1} relays behind rst_n, last cell {built.get(f"{s:02d}")} in the compiled simulation')
    text = subprocess.run(['vvp', '-n', str(out)], check=True, capture_output=True, text=True).stdout
    print(text, end='')
    ok = re.search(r'^END on=0000 off=0000$', text, re.M) and len(re.findall(r'^SLICE \d+ in_reset_with_die=1 released_with_die=1 last=0f$', text, re.M)) == 16
    print('PASS: all 16 slices follow the die reset' if ok else 'FAIL: slices do not follow the die reset')
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
