#!/usr/bin/env python3
"""rb_wait_stages.py BOUND.sv [...] [--width W] : register stages the bind put between the control plane (u_xr) and u_rbw.

In the bound RTL of one slice type every bit of u_rbw's inputs is followed back to its u_xr output and the registers passed are counted
(ot_dp_dly, ot_dp_st, plain posedge registers).  Required, else exit 1:
  i_v from rb_v and i_d[i] from rb_d[i], all 33 bits with one count;
  go from x_go, mode from x_mode, w[i] from c_d[96 + i] for i < 5 W, all with one count (the two counts may differ);
  one u_rbw per u_xr.  Unequal counts load the waits of another command or give a leaf the word of another cycle, without any fault.
"""
import argparse, pathlib, re, sys

ID = r'[A-Za-z_][\w$]*'


def conns(text):
    out = {}
    for m in re.finditer(r'\.(' + ID + r')\s*\(((?:[^()]|\([^()]*\))*)\)', text): out[m[1]] = m[2].strip()
    return out


class Net:
    def __init__(self, text):
        text = re.sub(r'//[^\n]*|/\*.*?\*/', '', text, flags=re.S); self.w, self.drv, self.inst = {}, {}, []
        for m in re.finditer(r'\b(?:wire|reg|logic)\s*(?:\[(\d+):(\d+)\])?\s*(' + ID + r')\s*(=)?', text): self.w[m[3]] = int(m[1] or 0) + 1
        for st in text.split(';'):
            st = st.strip(); m = re.search(r'\balways\s*@\s*\(\s*posedge\s+' + ID + r'\s*\)\s*(' + ID + r')\s*<=\s*(.*)$', st, re.S)
            if m: self.put(m[1], m[2], 1); continue
            m = re.search(r'\bassign\s+(' + ID + r'(?:\s*\[[^\]]*\])?)\s*=\s*(.*)$', st, re.S) or re.search(r'\bwire\s*(?:\[[^\]]*\])?\s*(' + ID + r')\s*=\s*(.*)$', st, re.S)
            if m: self.put(m[1], m[2], 0); continue
            m = re.search(r'\b(' + ID + r')\s*(?:#\s*\(((?:[^()]|\((?:[^()]|\([^()]*\))*\))*)\))?\s*(' + ID + r')\s*\((\s*\..*)\)$', st, re.S)
            if not m: continue
            p, c = conns(m[2] or ''), conns(m[4])
            if m[1] in ('ot_dp_dly', 'ot_dp_st'):
                D = int(re.sub(r"^\d*'d", '', p.get('D', '1'))) if m[1] == 'ot_dp_dly' else 1
                if 'q' in c and 'd' in c: self.put(c['q'], c['d'], D)
            else: self.inst.append((m[1], m[3], c))

    def bits(self, e):
        """expression -> bits, LSB first: (net, index), '0'/'1', or None for anything but wires, slices, concatenations, constants"""
        e = e.strip()
        if e.startswith('{') and e.endswith('}'):
            d, part, parts = 0, '', []
            for ch in e[1:-1]:
                d += ch in '{[('; d -= ch in '}])'
                if ch == ',' and d == 0: parts.append(part); part = ''
                else: part += ch
            parts.append(part)
            if re.match(r'\s*\d+\s*\{', parts[0]) and len(parts) == 1:
                n, r = parts[0].split('{', 1); return self.bits(r.rsplit('}', 1)[0]) * int(n)
            return [b for p in reversed(parts) for b in self.bits(p)]
        m = re.fullmatch(r"(\d+)'([bdh])([0-9a-fA-F_]+)", e)
        if m: v = int(m[3].replace('_', ''), dict(b=2, d=10, h=16)[m[2]]); return [str(v >> i & 1) for i in range(int(m[1]))]
        m = re.fullmatch('(' + ID + r')\s*(?:\[\s*(\d+)\s*(?::\s*(\d+)\s*)?\])?', e)
        if not m: return [None]
        if m[2] is None: return [(m[1], i) for i in range(self.w.get(m[1], 1))]
        return [(m[1], i) for i in range(int(m[3] or m[2]), int(m[2]) + 1)]

    def put(self, q, d, n):
        q, d = self.bits(q), self.bits(d)
        for i, b in enumerate(q):
            if isinstance(b, tuple): self.drv[b] = (d[i] if i < len(d) else None, n)

    def back(self, b):
        n = 0
        while b in self.drv: b, k = self.drv[b]; n += k
        return b, n


def check(name, text, W=10):
    N = Net(text); xr = [i for i in N.inst if re.fullmatch(r'ot_s81sl_xrt[13]\w*', i[0])]; rb = [i for i in N.inst if i[0] == 'ot_s81sl_rbw']; bad = []
    if len(rb) != 1 or len(xr) != 1: return [f'{name}: {len(rb)} ot_s81sl_rbw and {len(xr)} xrt instances, not one each'], None
    src = {b: (p, i) for p in ('rb_v', 'rb_d', 'x_go', 'x_mode', 'c_d') for i, b in enumerate(N.bits(xr[0][2].get(p, '')))}; c = rb[0][2]; got = {}
    for grp, L in (('rb', [('i_v', 0, ('rb_v', 0))] + [('i_d', i, ('rb_d', i)) for i in range(32)]),
                   ('go', [('go', 0, ('x_go', 0)), ('mode', 0, ('x_mode', 0))] + [('w', i, ('c_d', 96 + i)) for i in range(5 * W)])):
        cnt = {}
        for p, i, want in L:
            e = N.bits(c.get(p, '')); b, n = N.back(e[i]) if i < len(e) else (None, 0)
            if src.get(b) != want: bad.append(f'{name}: u_rbw.{p}[{i}] comes from {src.get(b, b)}, not from u_xr.{want[0]}[{want[1]}]')
            cnt.setdefault(n, []).append(f'{p}[{i}]')
        got[grp] = sorted(cnt)
        if len(cnt) != 1: bad.append(f'{name}: different stage counts at u_rbw: ' + ', '.join(f'{n} on {len(v)} bits ({v[0]}..{v[-1]})' for n, v in sorted(cnt.items())))
    return bad, got


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('bound', nargs='+'); ap.add_argument('--width', type=int, default=10); a = ap.parse_args(); bad = []
    for f in a.bound:
        b, got = check(pathlib.Path(f).name, pathlib.Path(f).read_text(), a.width); bad += b
        if got: print(f'{f}: stages before u_rbw: rb_v/rb_d {got["rb"]}, x_go/x_mode/c_d {got["go"]}')
    print(*bad[:20], sep='\n') if bad else None
    print(f'RB_WAIT_STAGES {"FAIL" if bad else "PASS"}: {len(a.bound)} files, {len(bad)} findings'); return 1 if bad else 0


if __name__ == '__main__': sys.exit(main())
