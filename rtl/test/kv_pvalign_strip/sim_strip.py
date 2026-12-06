"""Simulate intact as-built PV strip relay cones at the arithmetic operand boundary.

Usage: python sim_strip.py BIND OUTPUT_DIRECTORY REPOSITORY
Reference bypasses only the additional CL ingress repeaters, preserving the original
strip scheduling, packing and bit wiring. Each simulation uses the real relay and
slice RTL, and samples the multiply inputs on take. Arithmetic is outside the cone.
"""
import argparse
import collections
import gzip
import hashlib
import json
import pathlib
import re
import subprocess

NET = re.compile(r'\b(n_\w+)\[')
PORT = re.compile(r'\.(\w+)\(([^()]*)\)')
CELL = re.compile(r'^  qkd_rlys_\d+ (pvw_\d+__\w+) ')
BANK = re.compile(r' (pvw_[01]__u_s\d+_b\d+) \(')


def build(bind, out, repo, composition):
    out.mkdir(parents=True, exist_ok=True)
    netlist = bind / 'die_bound_native_mission_lc_kst2.v'
    widths, drivers, banks = {}, collections.defaultdict(list), {}
    for line in netlist.read_text().splitlines():
        decl = re.fullmatch(r'  wire \[(\d+):0\] (n_\w+);', line)
        if decl:
            widths[decl[2]] = 1 + int(decl[1])
        match = CELL.match(line)
        if match:
            ports = dict(PORT.findall(line))
            for net in set(NET.findall(ports['b'])):
                drivers[net].append((match[1], ports, line))
        match = BANK.search(line)
        if match:
            banks[match[1]] = dict(PORT.findall(line))
    assert len(banks) == 512
    sampled = {}
    bank_offsets = {}
    dist = collections.Counter()
    for bank, ports in banks.items():
        used, inputs = {}, set()

        def visit(net):
            if net not in drivers:
                inputs.add(net)
                return
            for name, pins, line in drivers[net]:
                if name not in used:
                    used[name] = (pins, line)
                    for dep in set(NET.findall(pins['a'])):
                        visit(dep)

        visit(NET.match(ports['bc'])[1])
        cl = [n for n in used if re.search(r'__u_CL[01]_0_r0$', n)]
        assert len(cl) == 1, (bank, cl)
        extra = sum(n.startswith(cl[0]+'_x') for n in used)
        bank_offsets[bank] = extra
        key = (cl[0], extra)
        dist[key] += 1
        sampled.setdefault(key, (bank, ports, used, inputs, extra))
    print('asbuilt_sha256', hashlib.sha256(netlist.read_bytes()).hexdigest(), flush=True)
    print('strip_groups', sorted(dist.items()), flush=True)

    if composition:
        # Translate flattened bank labels to the pair macro's physical ports.
        # The pin-specific membership is authoritative, including port swaps.
        with gzip.open(composition, 'rt') as fh:
            cores = json.load(fh)['cores']
        mapping = {}
        for core in cores:
            if core['module'] != 'kv3_pv_pair':
                continue
            for port in ('s0__pv2', 's1__pv2'):
                bits = core['ports'][port]['bits']
                member, = {pin['member'] for group in bits for pin in group}
                key = core['inst'] + '.' + port
                assert len(bits) == 256 and key not in mapping
                mapping[key] = [bank_offsets[member], member]
        assert len(mapping) == len(banks) == len({v[1] for v in mapping.values()})
        (out/'strip_map.json').write_text(json.dumps(mapping, indent=1, sort_keys=True) + '\n')
        del cores

    relay = 'rtl/qwen_sys/kv_rly_std_20261016/qkd_rlys.sv'
    slice_rtl = 'rtl/hdc/nearhbm/ot_qwen_tp8_pv_slice_lc_gen.sv'
    for src in (relay, slice_rtl):
        (out/pathlib.Path(src).name).write_bytes(subprocess.check_output(
            ['git', '-C', repo, 'show', 'HEAD:'+src]))
    for bank, ports, used, inputs, extra in sampled.values():
        lines = ['`timescale 1ps/1ps', 'module cone #(parameter GOLD=0, PAD=0)(input clk, output take, output [166:0] observed);',
                 'wire [0:0] n_clk_core_c=clk;']
        outs = set()
        for name, (pins, line) in sorted(used.items()):
            outs.update(NET.findall(pins['b']))
        for net in sorted(outs):
            lines.append(f'wire [{widths[net]-1}:0] {net};')
        # Boundary words change on falling edges. Local per-word seeds guarantee
        # identical stimuli across DUT/reference/controls and distinguish streams.
        for i, net in enumerate(sorted(inputs)):
            width = widths[net]
            lines += [f'reg [{32*((width+31)//32)-1}:0] stim{i}; integer seed{i}={197+i}; integer k{i};',
                      f'wire [{width-1}:0] {net}=stim{i}[{width-1}:0];',
                      f'always @(negedge clk) for(k{i}=0;k{i}<{width};k{i}=k{i}+32) '
                      f'stim{i}[k{i}+:32]=$random(seed{i});']
        for name, (pins, line) in sorted(used.items()):
            if re.fullmatch(r'.*__u_CL[01]_0_r0_x[23]', name):
                lines += [f'if(GOLD) assign {pins["b"]}={pins["a"]}; else begin', line, 'end']
            else:
                lines.append(line)
        lines += [f'wire [255:0] v0={ports["pv2"]};',
                  'reg [255:0] vd[0:2]; always @(posedge clk) begin vd[0]<=v0;vd[1]<=vd[0];vd[2]<=vd[1];end',
                  'wire [255:0] vv; if(PAD==0) assign vv=v0; else assign vv=vd[PAD-1];',
                  'ot_qwen_tp8_pv_slice_lc_t #(.RESET_PIN(1)) bank(.clk(clk),.rst_n(1\'b1),',
                  f'.pv2(vv),.pe2({ports["pe2"]}),.bc({ports["bc"]}),.bcx({ports["bcx"]}));',
                  'assign take=bank.u_slice.take;',
                  'assign observed={bank.c_r,bank.u_slice.e,bank.u_slice.v}; endmodule',
                  'module tb; reg clk=0; always begin #416 clk=1; #417 clk=0; end',
                  f'localparam D={extra}; wire [166:0] g,r,f,m; wire tg,tr,tf,tm;',
                  'cone #(.GOLD(1)) ref0(clk,tg,g); cone raw(clk,tr,r);',
                  'cone #(.PAD(D)) fixed0(clk,tf,f); cone #(.PAD(D+1)) mutant(clk,tm,m);',
                  'reg [166:0] hist[0:2]; integer cycle=0,n=0,bad=0,control=0,correct=0;',
                  'always @(negedge clk) begin hist[2]=hist[1];hist[1]=hist[0];hist[0]=g;',
                  'if(cycle>96) begin',
                  'if ((^hist[D])===1\'bx || (^r)===1\'bx || (^f)===1\'bx || (^m)===1\'bx) $fatal(1,"unknown operand %h %h",hist[D],r);',
                  'if ({tr,tf,tm} !== {3{hist[D][145]}} || r[166:128]!==hist[D][166:128]) $fatal(1,"cmd/e");',
                  'if(tr) begin n=n+1; bad=bad+(r!==hist[D]); correct=correct+(f!==hist[D]);control=control+(m!==hist[D]);end end',
                  'if(cycle==288)begin $display("bank=%s delta=%0d takes=%0d raw_bad=%0d fixed_bad=%0d mutant_bad=%0d",',
                  f'"{bank}",D,n,bad,correct,control);',
                  'if(n==0||correct!=0||control!=n||bad!=(D==0?0:n)) $fatal(1,"alignment");$finish;end',
                  'cycle=cycle+1;end endmodule']
        sv = out/(bank+'.sv')
        sv.write_text('\n'.join(lines)+'\n')
        exe = out/(bank+'.vvp')
        # -i leaves only arithmetic and memory internals unresolved. No observed
        # signal depends on those outputs; explicit X checks enforce this at runtime.
        subprocess.run(['iverilog', '-g2012', '-i', '-s', 'tb', '-o', exe, sv,
                        out/pathlib.Path(relay).name, out/pathlib.Path(slice_rtl).name], check=True)
        subprocess.run(['vvp', exe], check=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    for arg in ('bind', 'out', 'repo'):
        parser.add_argument(arg, type=pathlib.Path)
    parser.add_argument('--composition', type=pathlib.Path,
                        help='optional as-built composition JSON.gz for the physical bank-port map')
    a = parser.parse_args()
    build(a.bind, a.out, a.repo, a.composition)
