#!/usr/bin/env python3
"""SVC-SCHED/ADOPT: read the schedule constants (gd = role[21:14], P.V slot with ALLQ) the BOUND netlist actually holds.

usage: svc_netlist_rom.py BIND_DIR [--expect HEADER_rs_roles.svh] [--json OUT]
Streams BIND_DIR/asbuilt.json, takes the 16 dsdv_svc_rs_c* modules (one per slice) and constant-evaluates the D cone of the
role / pvs registers (sid = instance number where it is a module input; a_allq forced 1).  Exit 1 if a value differs from the
header or cannot be evaluated."""
import argparse, hashlib, json, re, shlex, sys
from pathlib import Path

HEAD = re.compile(r'^    "([^"]+)": \{$')
MOD = re.compile(r'^dsdv_svc_rs_c(_j7_hi4)?\$dv_die\.u_rsv_(\d\d)(\.u)+$')


def modules(path):
    name, buf = None, []

    def done():
        t = ''.join(buf).rstrip()
        return json.JSONDecoder().raw_decode(t[t.index('{'):])[0]
    with open(path) as f:
        for line in f:
            if line.startswith('    "'):
                m = HEAD.match(line.rstrip('\n'))
                if m:
                    if name:
                        yield name, done()
                    name = m.group(1) if MOD.match(m.group(1)) else None
                    buf = ['{\n'] if name else []
                    continue
            if name:
                buf.append(line)
    if name:
        yield name, done()


class Unknown(Exception):
    pass


def evaluator(m, forced):
    drv = {}
    for c in m['cells'].values():
        for p, bits in c['connections'].items():
            if c.get('port_directions', {}).get(p) == 'output':
                for i, b in enumerate(bits):
                    if isinstance(b, int):
                        drv[b] = (c, p, i)
    memo = {}

    def val(b):
        if isinstance(b, str):
            if b in ('0', '1'):
                return int(b)
            raise Unknown('constant ' + b)
        if b in forced:
            return forced[b]
        if b in memo:
            return memo[b]
        if b not in drv:
            raise Unknown(f'undriven bit {b}')
        c, p, i = drv[b]
        t, con = c['type'], c['connections']
        vec = lambda k: [val(x) for x in con[k]]
        num = lambda k: sum(v << j for j, v in enumerate(vec(k)))
        at = lambda k: val(con[k][i]) if i < len(con[k]) else 0
        if t == '$buf':
            r = at('A')
        elif t == '$not':
            r = 1 - at('A')
        elif t in ('$and', '$or', '$xor'):
            # short circuit on a controlling operand
            def tryv(k):
                try:
                    return at(k)
                except Unknown:
                    return None
            x, y = tryv('A'), tryv('B')
            if t == '$and' and 0 in (x, y):
                r = 0
            elif t == '$or' and 1 in (x, y):
                r = 1
            elif x is None or y is None:
                raise Unknown(t)
            else:
                r = x & y if t == '$and' else x | y if t == '$or' else x ^ y
        elif t in ('$eq', '$ne'):
            e = int(num('A') == num('B'))
            r = (e if t == '$eq' else 1 - e) if i == 0 else 0
        elif t in ('$logic_not', '$reduce_or', '$reduce_bool', '$reduce_and'):
            v = vec('A')
            r = 0 if i else (int(not any(v)) if t == '$logic_not' else int(all(v)) if t == '$reduce_and' else int(any(v)))
        elif t in ('$logic_and', '$logic_or'):
            a, b2 = any(vec('A')), any(vec('B'))
            r = 0 if i else int(a and b2 if t == '$logic_and' else a or b2)
        elif t == '$mux':
            r = val(con['B' if val(con['S'][0]) else 'A'][i])
        elif t == '$pmux':
            w = len(con['Y'])
            sel = [k for k, s in enumerate(con['S']) if val(s)]
            if len(sel) > 1:
                raise Unknown('pmux multiple select')
            r = val(con['B'][sel[0] * w + i]) if sel else val(con['A'][i])
        elif t == '$bmux':
            w = len(con['Y'])
            r = val(con['A'][num('S') * w + i])
        elif t in ('$mem_v2', '$mem'):
            # asynchronous ROM read (the role / P.V slot functions become memories)
            par = c['parameters']
            n = lambda k, d=0: int(par[k], 2) if isinstance(par.get(k), str) else int(par.get(k, d))
            w, size, ab, off = n('WIDTH'), n('SIZE'), n('ABITS'), n('OFFSET')
            if n('WR_PORTS') or n('RD_CLK_ENABLE'):
                raise Unknown('memory is not an asynchronous ROM')
            if p != 'RD_DATA':
                raise Unknown('mem port ' + p)
            port, k = divmod(i, w)
            addr = sum(val(x) << j for j, x in enumerate(con['RD_ADDR'][port * ab:(port + 1) * ab]))
            init = par['INIT']
            pos = (addr - off) * w + k
            ch = init[len(init) - 1 - pos] if 0 <= addr - off < size and pos < len(init) else 'x'
            if ch not in '01':
                raise Unknown(f'ROM word {addr} bit {k} is {ch}')
            r = int(ch)
        else:
            raise Unknown(f'cell {t}')
        memo[b] = r
        return r
    return val, drv


def reg_value(m, sid, reg, lo, hi):
    forced = {}
    for pn, p in m['ports'].items():
        if pn == 'sid' and p['direction'] == 'input':
            for i, b in enumerate(p['bits']):
                if isinstance(b, int):
                    forced[b] = (sid >> i) & 1
    nets = m['netnames']
    if 'a_allq' in nets:
        for b in nets['a_allq']['bits']:
            if isinstance(b, int):
                forced[b] = 1
    val, drv = evaluator(m, forced)
    bits = nets[reg]['bits']
    out = 0
    if not 0 <= lo < hi <= len(bits) or len(bits) != {"role":22,"pvs":10}.get(reg):
        raise Unknown(f"{reg} width {len(bits)} incompatible with requested {lo}:{hi}")
    for k, b in enumerate(bits[lo:hi]):
        if isinstance(b, str):
            v = val(b)
        else:
            c, p, i = drv[b]
            hop = 0
            while c['type'] == '$buf' and hop < 16:
                c, p, i = drv[c['connections']['A'][i]]
                hop += 1
            if 'dff' not in c['type']:
                raise Unknown(f'{reg}[{lo + k}] driven by {c["type"]}, not a flop')
            v = val(c['connections']['D'][i])
        out |= v << k
    return out


def active_source(text, defines):
    """Evaluate the generated header's conditional subset, rejecting unsupported directives."""
    result = []
    stack = []
    for line in re.sub(r"/\*.*?\*/", "", text, flags=re.S).splitlines():
        code = line.split("//", 1)[0].strip()
        if code.startswith("`"):
            fields = code[1:].split()
            if len(fields) == 2 and fields[0] in ("ifdef", "ifndef"):
                selected = (fields[1] in defines) == (fields[0] == "ifdef")
                stack.append((selected, False))
            elif fields == ["else"] and stack and not stack[-1][1]:
                stack[-1] = (not stack[-1][0], True)
            elif fields == ["endif"] and stack:
                stack.pop()
            else:
                raise ValueError(f"Unsupported or malformed header directive: {code}")
        elif all(active for active, _ in stack):
            result.append(code)
    if stack:
        raise ValueError("Unclosed conditional in role header")
    return "\n".join(result)


def header_values(path, defines):
    text = active_source(Path(path).read_text(), defines)
    def table(fn, pattern, radix, width):
        body = re.search(r"function\s+automatic\s+\[" + str(width - 1) + r":0\]\s+" + fn +
                         r"\b(.*?)endfunction", text, re.S)
        if body is None:
            raise ValueError(f"Missing active {fn} table")
        entries = [(int(k), int(v, radix)) for k, v in re.findall(pattern, body[1])]
        out = dict(entries)
        if set(out) != set(range(16)) or len(entries) != 16 or any(v >= (1 << width) for v in out.values()):
            raise ValueError(f"{fn} needs exactly sixteen distinct in-range entries")
        return out
    rs = table("rs_role", r"4'd(\d+):\s*rs_role\s*=\s*22'h([0-9a-fA-F]+)\s*;", 16, 22)
    pv = table("rs_pvslot_all", r"4'd(\d+):\s*rs_pvslot_all\s*=\s*10'd(\d+)\s*;", 10, 10)
    return {s: w >> 14 for s, w in rs.items()}, rs, pv


def actual_defines(ys):
    lines = [line for line in ys.read_text().splitlines() if line.startswith("read_slang ")]
    if len(lines) != 1:
        raise ValueError("Expected one read_slang elaboration command")
    flags = shlex.split(lines[0])
    if "-D" in flags or any("+define+" in f for f in flags):
        raise ValueError("Unexpected preprocessor flag spelling")
    return {f[2:].split("=",1)[0] for f in flags if f.startswith("-D")}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('bind_dir', type=Path)
    ap.add_argument('--expect')
    ap.add_argument('--json')
    a = ap.parse_args()
    ys = a.bind_dir / "asbuilt.ys"
    defines = actual_defines(ys)
    exp = header_values(a.expect, defines) if a.expect else None
    alt_defines = defines ^ {"RTLGAP_MUT_ALLQ_SLOT"}
    mutant = header_values(a.expect, alt_defines) if exp else None
    res, bad = {}, []
    for name, m in modules(a.bind_dir / 'asbuilt.json'):
        sid = int(MOD.match(name).group(2))
        if sid in res:
            raise ValueError(f"Duplicate resolved slice {sid}: {name}")
        r = dict(module=name)
        for key, reg, lo, hi in (('gd', 'role', 14, 22), ('role', 'role', 0, 22), ('pvs', 'pvs', 0, 10)):
            try:
                r[key] = reg_value(m, sid, reg, lo, hi)
            except (Unknown, KeyError) as e:
                r[key] = None
                r.setdefault('why', {})[key] = repr(e)
        if exp:
            r['expect_gd'] = exp[0][sid]
            r['expect_pvs'] = exp[2][sid]
            if r['gd'] != exp[0][sid] or r['role'] != exp[1][sid]:
                bad.append((sid, 'role', r['role'], exp[1][sid]))
            if r['pvs'] != exp[2][sid]:
                bad.append((sid, 'pvs', r['pvs'], exp[2].get(sid)))
        res[sid] = r
    out = dict(bind_dir=str(a.bind_dir), expect=a.expect, slices={str(k): res[k] for k in sorted(res)}, mismatches=bad,
               n_slices=len(res), active_defines=sorted(defines),
               header_sha256=hashlib.sha256(Path(a.expect).read_bytes()).hexdigest() if exp else None,
               elaboration_script_sha256=hashlib.sha256(ys.read_bytes()).hexdigest(),
               opposite_slot_mutant_mismatches=([sid for sid, row in sorted(res.items())
                                                if row["pvs"] != mutant[2][sid]] if mutant else None))
    if a.json:
        Path(a.json).write_text(json.dumps(out, indent=1) + '\n')
    for s in sorted(res):
        print(s, 'gd', res[s]['gd'], 'role', None if res[s]['role'] is None else '%06x' % res[s]['role'], 'pvs', res[s]['pvs'], res[s].get('why', ''))
    ok = (set(res) == set(range(16)) and not bad and
          (not mutant or out["opposite_slot_mutant_mismatches"] == [10,12])) and all(res[s]['gd'] is not None and res[s]['pvs'] is not None for s in res)
    print('ROM-IN-NETLIST', 'PASS' if ok else 'FAIL', 'mismatches', len(bad), bad[:6])
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
