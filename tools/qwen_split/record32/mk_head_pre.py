#!/usr/bin/env python3
"""mk_head_pre.py IN.sv OUT.sv      (S81-RTL-MAIN 2026-12-25, QC glue OT_QC_GS_HEAD)
qfd_mu_head_context_tx_lctx32 (a generated netlist, every gate a kept cell) -> qfd_mu_head_context_tx_lctx32p: the write enables of the four
descriptor entries come in REGISTERED on the edge of the descriptor (desc_we) instead of being decoded behind it.
  desc_we[3*u+k] == descriptor_v && descriptor_tag[44:43] == u, three copies k per user (24 / 24 / 13 loads): 0 added cycles.
Before: tag -> owner decode -> enable net with 48 loads -> 61 data muxes per user (glue TT -147 ps on 190 ends).
The nets are found by FUNCTION (random simulation of the whole netlist), never by name; the count is checked.  The edit is proved, not
trusted: prove_head_pre.sh compares every next state and output with the original under that binding, for arbitrary state."""
import random
import re
import sys

N = 4096
M = (1 << N) - 1
OLD, NEW = 'qfd_mu_head_context_tx_lctx32', 'qfd_mu_head_context_tx_lctx32p'


def parse(t):
    inst = [(k, i, dict(re.findall(r"\.(\w+)\(([^)]*)\)", s)))
            for k, i, s in re.findall(r'qfd_headtx32_(\w+) #\(\.ID\((\d+)\)\) u_\d+\(([^;]*)\);', t)]
    names = {}
    for lhs, rhs in re.findall(r'assign (.*?) = (.*?);', t):
        if re.fullmatch(r'\{?n_\d+(,n_\d+)*\}?', lhs.strip()):
            for i, b in enumerate(reversed(re.findall(r'n_\d+', lhs))):
                names[b] = (rhs.strip(), i)
    return inst, names


def simulate(inst, names, rng):
    val = {"1'b0": 0, "1'b1": M}
    val.update({b: rng.getrandbits(N) for b in names})
    todo = []
    for k, i, p in inst:
        if k.startswith('dff'):
            val[p['Q']] = rng.getrandbits(N)
        else:
            todo.append((k, i, p))
    while todo:
        rest = []
        for k, i, p in todo:
            a = [p[x] for x in 'ABS' if x in p]
            if not all(x in val for x in a):
                rest.append((k, i, p))
                continue
            a = [val[x] for x in a]
            val[p['Y']] = (a[0] & a[1] if k == 'and' else a[0] | a[1] if k == 'or' else a[0] ^ a[1] if k == 'xor' else ~a[0] & M if k == 'not'
                           else (a[2] & a[1]) | (~a[2] & a[0] & M))
        if len(rest) == len(todo):
            raise SystemExit(f'mk_head_pre: {len(rest)} gates without a driver')
        todo = rest
    return val


def main(argv):
    t = open(argv[1]).read()
    inst, names = parse(t)
    if len(inst) != len(re.findall(r'\bu_\d+\(', t)):
        raise SystemExit('mk_head_pre: not every instance was read')
    port = {v: b for b, v in names.items()}
    v, o0, o1 = port[('descriptor_v', 0)], port[('descriptor_tag', 43)], port[('descriptor_tag', 44)]
    val = simulate(inst, names, random.Random(1225))
    drv = {p['Y']: (k, i, p) for k, i, p in inst if 'Y' in p}
    flops = {p['Q'] for k, _, p in inst if k.startswith('dff')}
    drop, add, held_new = set(), [], []
    for u in range(4):
        we = val[v] & (val[o0] if u & 1 else ~val[o0]) & (val[o1] if u & 2 else ~val[o1]) & M
        nets = sorted((b for b in drv if val[b] == we), key=lambda b: int(b[2:]))
        if len(nets) != 3:
            raise SystemExit(f'mk_head_pre: user {u}: {len(nets)} enable nets, expected 3')
        for k, b in enumerate(nets):
            drop.add(drv[b][1])
            add.append(f'assign {b} = desc_we[{3 * u + k}];')
        # held[u] | desc_we[u]: every net with that function becomes one OR of the register and the enable
        # (a data mux whose input is a constant 1 has the same function and already sits right behind the enable: left alone)
        hits = [(b, q) for q in flops for b in drv if val[b] == val[q] | we and not (drv[b][0] == 'mux' and drv[b][2]['S'] in nets)]
        if not hits or len({q for _, q in hits}) != 1:
            raise SystemExit(f'mk_head_pre: user {u}: held-or-enable nets {hits}')
        hits.sort(key=lambda h: int(h[0][2:]))
        b, q = hits[0]
        drop.update(drv[h][1] for h, _ in hits)
        held_new.append(f'(* keep_hierarchy="yes" *) qfd_headtx32_or #(.ID({drv[b][1]})) u_{drv[b][1]}(.A({q}),.B(desc_we[{3 * u + 2}]),.Y({b}));')
        held_new += [f'assign {h} = {b};' for h, _ in hits[1:]]
    out = []
    for line in t.splitlines():
        m = re.search(r'qfd_headtx32_\w+ #\(\.ID\((\d+)\)\) u_\d+\(', line)
        if m and m[1] in drop:
            continue
        out.append(line)
    s = '\n'.join(out) + '\n'
    head = f'module {OLD}(tx_v_pub,'
    if s.count(head) != 1 or s.count('input wire [0:0] descriptor_v;') != 1 or s.count('\nendmodule') != 1:
        raise SystemExit('mk_head_pre: header not as expected')
    s = s.replace(head, f'module {NEW}(desc_we,tx_v_pub,').replace('input wire [0:0] descriptor_v;', 'input wire [11:0] desc_we;\ninput wire [0:0] descriptor_v;')
    # drop gates that only fed the removed decoders
    s = s.replace('\nendmodule', '\n' + '\n'.join(add + held_new) + '\nendmodule')
    dead = 0
    while True:
        inst2, _ = parse(s)
        used = set(re.findall(r'n_\d+', ' '.join(p[x] for _, _, p in inst2 for x in p if x not in 'YQ')))
        used |= {b for a in re.findall(r'assign [^=]*=([^;]*;)', s) for b in re.findall(r'n_\d+', a)}
        gone = {i for k, i, p in inst2 if 'Y' in p and p['Y'] not in used}
        if not gone:
            break
        dead += len(gone)
        s = '\n'.join(ln for ln in s.splitlines() if not ((m := re.search(r'qfd_headtx32_\w+ #\(\.ID\((\d+)\)\) u_\d+\(', ln)) and m[1] in gone)) + '\n'
    s = s.replace('// Generated fixed', '// GENERATED by tools/qwen_split/record32/mk_head_pre.py from qfd_mu_head_context_tx_lctx32.sv (registered write enables, 0 added cycles).\n// Generated fixed', 1)
    open(argv[2], 'w').write(s)
    print(f'mk_head_pre: 12 enable nets, {len(drop)} gates replaced, {dead} dead gates removed')


if __name__ == '__main__':
    main(sys.argv)
