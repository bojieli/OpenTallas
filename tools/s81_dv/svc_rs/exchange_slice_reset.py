#!/usr/bin/env python3
"""Exchange the inverter before a service slice's reset for a buffer, in ONE generated kit (gen/<type>), before its synthesis.

    exchange_slice_reset.py KIT                    in the gap after `KW_STAGE_RC resume_inputs 0` and before `kit_resume.py inputs`
    exchange_slice_reset.py KIT --netlist FILE.v   after synthesis, reads only: which cell is u_rinv now?

Why: the die source puts INVx2 rinv_rsv_NN before each slice, but the slice's reset is active-low like the die's: the slice stays in reset while
the die runs (check_service_reset_chain.py).  The corrected die source comes separately; until a unit is bound from it, its kit needs this.

Last line on success, rc 0:
    SLICE-RESET GREEN rinv_rsv_NN INVx2 -> BUFx8, <file> <sha before> -> <sha after>
    SLICE-RESET GREEN <type> has no reset cell, as the map says, nothing changed        (the _rs and _att halves)
    SLICE-RESET GREEN already exchanged, <file> <sha>
Everything else is rc 1 with SLICE-RESET REFUSED and changes nothing.

Only the copy inside the kit that config.mk names (VERILOG_FILES) is changed: a new file is written and renamed over it, so a hard link to
another folder keeps its old content.  NOT covered by the kit's source seal: kit_rtl_paths.json / kit_topology.json describe the unexchanged
copy beside gen/, which stays as it is.  The exchange is recorded in slice_reset_exchange.json, and by the input list written after it."""
import argparse
import datetime
import hashlib
import json
import os
import re
import sys
from pathlib import Path

OLD, NEW, RECORD = 'INVx2_ASAP7_75t_R', 'BUFx8_ASAP7_75t_R', 'slice_reset_exchange.json'
CELL = re.compile(r'(// as-built rinv_rsv_(\d\d)\n\s*)(\w+)( (u_rinv(?:_rsv_\d\d)?) \(\s*\.A\((\w+)\),\s*\.Y\((\w+)\)\s*\);)')
# type -> slice.  Plan t291b (ff0b5160406a) partitions svc_0 .. svc_15 and their types; the as-built map of the forms puts rinv_rsv_NN into
# partition svc_NN, never into its second half svc_NN_rs / svc_NN_att
OWNER = dict(svc_lo_dsdv_svc_rs_w__t1=0, svc_hi_dsdv_svc_rs__t1=1, svc_lo_dsdv_svc_rs__t1=2, svc_hi_dsdv_svc_rs__t2=3, svc_lo_dsdv_svc_rs__t2=4,
             svc_hi_dsdv_svc_pvso_entry__t1=5, svc_lo_dsdv_svc_rs__t3=6, svc_hi_dsdv_svc_rs__t3=7, svc_lo_dsdv_svc_rs__t4=8, svc_hi_dsdv_svc_rs__t4=9,
             svc_lo_dsdv_svc_rs__t5=10, svc_hi_dsdv_svc_pvso_entry__t2=11, svc_lo_dsdv_svc_rs__t6=12, svc_hi_dsdv_svc_rs__t5=13,
             svc_lo_dsdv_svc_rs__t7=14, svc_hi_dsdv_svc_rs__t6=15)
HALF = ('svc_hi_dsdv_svc_rs__t1_rs', 'svc_hi_dsdv_svc_rs__t2_att', 'svc_hi_dsdv_svc_pvso_entry__t1_rs', 'svc_hi_dsdv_svc_rs__t3_rs',
        'svc_hi_dsdv_svc_rs__t4_att', 'svc_hi_dsdv_svc_pvso_entry__t2_rs', 'svc_hi_dsdv_svc_rs__t5_att', 'svc_hi_dsdv_svc_rs__t6_rs')


class Refused(Exception):
    pass


def sha(data):
    return hashlib.sha256(data).hexdigest()


def sources(kit):
    """the files synthesis reads, all inside the kit"""
    cfg = kit / 'config.mk'
    if not cfg.is_file():
        raise Refused(f'{kit} has no config.mk: give the folder gen/<type>')
    lines = re.findall(r'^(?:override )?export VERILOG_FILES\s*(\S?=)\s*(.*)$', cfg.read_text(), re.M)
    out = []
    for op, names in lines:
        out = (out if op == '+=' else []) + names.split()
    files = []
    for n in out:
        if not n.startswith('/work/'):
            raise Refused(f'synthesis reads {n}, outside the kit')
        p = kit / n[len('/work/'):]
        if not p.is_file():
            raise Refused(f'{p} is missing')
        if not p.resolve().is_relative_to(kit.resolve()):
            raise Refused(f'synthesis reads {p.resolve()} through a link, outside the kit')
        files.append(p)
    if not files:
        raise Refused('config.mk names no VERILOG_FILES')
    return files


def modules(files):
    out = {}
    for p in files:
        for m in re.finditer(r'^\s*module\s+(\w+)\b.*?^\s*endmodule\b', p.read_text(errors='replace'), re.M | re.S):
            out.setdefault(m[1], re.sub(r'//[^\n]*|/\*.*?\*/', '', m[0], flags=re.S))
    return out


def opening(t, i):
    """index of the bracket that is open at i"""
    depth = 0
    for k in range(i - 1, -1, -1):
        depth += (t[k] == ')') - (t[k] == '(')
        if depth < 0:
            return k
    return -1


def instantiated(t, i):
    """module name of the instance whose port list encloses position i (just behind `.port(`)"""
    k = opening(t, opening(t, i))
    head = re.sub(r'\s*\[[^\]]*\]\s*$', '', t[:max(k, 0)].rstrip())
    head = re.sub(r'\w+$', '', head).rstrip()                             # the instance's name
    if head.endswith(')'):
        head = head[:opening(head, len(head) - 1)].rstrip()
        if not head.endswith('#'):
            return None
        head = head[:-1].rstrip()
    m = re.search(r'(\w+)$', head)
    return m and m[1]


def not_low(module, port, mods, arst, seen=()):
    """[] when every use of the module's port, down through its submodules, is an active-low reset; else the uses that are not"""
    if (module, port) in seen:
        return []
    t = mods.get(module)
    if t is None:
        return [f'{module} is not in the kit']
    seen, bad = (*seen, (module, port)), []
    for m in re.finditer(rf'(?<![\w.\'"`]){re.escape(port)}\b(?:\s*\[\w+\])?', t):
        before, after = t[:m.start()].rstrip(), t[m.end():].lstrip()
        line = t[t.rfind('\n', 0, m.start()) + 1:(t.find('\n', m.end()) + 1 or len(t) + 1) - 1].strip()
        if re.search(r'\bnegedge$|[!~]$', before) or (arst and re.search(r'`OT_ARST\($', before)):
            continue
        if re.search(r'\.\w+\s*\($', before) and after.startswith(')'):
            child = instantiated(t, m.start())
            bad += not_low(child, re.search(r'\.(\w+)\s*\($', before)[1], mods, arst, seen) if child else [f'{module}: {line[:80]}']
            continue
        alias = re.search(r'\b(?:assign|wire)\s+(?:\[[^\]]*\]\s*)?(\w+)\s*(?:\[\w+\])?\s*=\s*(?:\{\w+\{)?$', before)
        if alias and re.match(r'(?:\}\})?\s*;', after):
            bad += not_low(module, alias[1], mods, arst, seen)
            continue
        if re.search(r'\b(?:input|output|wire)\s+(?:wire\s+)?(?:\[[^\]]*\]\s*)?(?:\w+\s*,\s*)*$', t[:m.start()]) or re.search(r'\bassign$', before):
            continue                                                       # its declaration, or the left side of the alias
        bad.append(f'{module}: {line[:80]}')
    return bad


def readers(text, net, cell):
    """-> ([(module, instance, port)], other lines that use the net)"""
    text = text.replace(cell, '')
    inst, other = [], []
    for m in re.finditer(rf'\b{net}\b', text):
        line = text[text.rfind('\n', 0, m.start()) + 1:text.find('\n', m.end())].strip()
        if line.startswith('wire '):
            continue
        p = re.fullmatch(rf'\.(\w+)\({net}(?:\[0\])?\),?', line)
        if not p:
            other.append(line.split(' (')[0][:80])
            continue
        head = re.findall(r'^    (\w+)(?: #\([^\n]*\))? (\w+) \($', text[:m.start()], re.M)
        if not head:
            raise Refused(f'no instance found for {line}')
        inst.append((*head[-1], p[1]))
    return inst, other


def exchange(kit):
    type_ = kit.resolve().name
    if type_ not in OWNER and type_ not in HALF:
        raise Refused(f'{type_} is none of the 24 service types')
    files = sources(kit)
    record = kit / RECORD
    late = [p for p in [kit / 'kit_env_provenance.json', *kit.glob('run/results/**/1_*')] if p.exists()]
    bound = [p for p in files if p.name in (f's81p_{type_}_bound.sv', f'{type_}_part_bound.sv')]        # the second form: a unit cut in two
    if len(bound) != 1:
        raise Refused(f'{len(bound)} files s81p_{type_}_bound.sv / {type_}_part_bound.sv in VERILOG_FILES, expected 1')
    bound = bound[0]
    data = bound.read_bytes()
    text = data.decode()
    cells = list(CELL.finditer(text))
    named = sorted(set(re.findall(r'rinv_rsv_\d\d', ' '.join(re.findall(r'// as-built .*', text)))))
    use = [p.name for p in files for _ in re.finditer(rf'^\s*{OLD}\s+\\?\w', p.read_text(errors='replace'), re.M)]
    if type_ in HALF:
        if cells or named or 'u_rinv' in text or use:
            raise Refused(f'{type_} has a reset cell {named or use}, but the map gives it to the other half')
        return f'{type_} has no reset cell, as the map says, nothing changed'
    if len(cells) != 1 or len(named) != 1 or len(re.findall(r'\bu_rinv\w*', text)) != 1:
        raise Refused(f'{len(cells)} reset cells of the known form {named}, expected exactly 1: {type_} owns one')
    c = cells[0]
    slice_, cell, name, a, y = c[2], c[3], c[5], c[6], c[7]
    if int(slice_) != OWNER[type_] or name not in ('u_rinv', f'u_rinv_rsv_{slice_}'):
        raise Refused(f'the cell is {name} of slice {slice_}, but {type_} is slice {OWNER[type_]}')
    if cell == NEW:
        r = json.loads(record.read_text()) if record.is_file() else {}
        if r.get('after') != sha(data):
            raise Refused(f'the cell is already {NEW}, but {RECORD} does not say so')
        return f'already exchanged, {bound.name} {sha(data)[:12]}'
    if cell != OLD:
        raise Refused(f'the cell is {cell}, expected {OLD}')
    if use != [bound.name]:
        raise Refused(f'{OLD} is used {len(use)} times in the sources, expected once')
    if late:
        raise Refused(f'too late, {late[0].name} is already written: generate a new kit')
    if a != 'rst_n' or len(re.findall(r'\.rst_n\(rst_n\)', text)) < 1:
        raise Refused(f'the cell hangs on {a}, expected the active-low rst_n of the kit')
    inst, other = readers(text, y, c[0])
    if not inst:
        raise Refused(f'no register of the slice hangs on {y}: its polarity cannot be checked here')
    mods = modules(files)
    arst = {re.sub(r'\s+', ' ', d) for p in kit.glob('rtl/**/*') if p.is_file() for d in re.findall(r'`define\s+OT_ARST\((?:\w+)\)([^\n]*)', p.read_text(errors='replace'))}
    arst = bool(arst) and all(re.fullmatch(r' ?(or|,) negedge \w+ ?(//.*)?', d) or not d.strip() for d in arst)
    bad = sorted({b for module, _, port in inst for b in not_low(module, port, mods, arst)})
    if bad:
        raise Refused(f'not clearly active-low: {"; ".join(bad)[:600]}')
    if not any(re.search(rf'^module {NEW} \(input A, output Y\); assign Y = A; endmodule$', p.read_text(errors='replace'), re.M) for p in files):
        raise Refused(f'no model of {NEW} in the kit')
    paths = kit / 'kit_rtl_paths.json'
    sealed = ((json.loads(paths.read_text()).get('input_closure') or {}).get('files') or {}).get(bound.name) if paths.is_file() else None
    if sealed and sealed.get('sha256') != sha(data):
        raise Refused(f'{bound.name} is not the sealed source any more ({sha(data)[:12]}, sealed {str(sealed.get("sha256"))[:12]})')
    new = (text[:c.start(3)] + NEW + text[c.end(3):]).encode()
    tmp = bound.with_name(bound.name + '.new')
    with open(tmp, 'xb') as f:
        f.write(new)
        f.flush()
        os.fsync(f.fileno())
    os.chmod(tmp, bound.stat().st_mode & 0o777)
    os.replace(tmp, bound)
    if bound.read_bytes() != new:
        raise Refused(f'{bound} does not hold the new text')
    record.write_text(json.dumps(dict(
        schema='opentallas.s81.slice_reset_exchange.v1', utc=datetime.datetime.now(datetime.timezone.utc).strftime('%FT%TZ'),
        slice=int(slice_), file=str(bound.relative_to(kit)), instance=name, old=OLD, new=NEW, before=sha(data), after=sha(new),
        active_low=[f'{n} ({m}.{p})' for m, n, p in inst], also_read_by=other, sealed_source=sealed and sealed.get('sha256'),
        note='kit_rtl_paths.json, kit_topology.json and kit_assembly_elaborated.json describe the source before the exchange'), indent=1) + '\n')
    return f'rinv_rsv_{slice_} INVx2 -> BUFx8, {bound.name} {sha(data)[:12]} -> {sha(new)[:12]}'


def after_synthesis(kit, netlist):
    text = netlist.read_text(errors='replace')
    got = re.findall(r'^\s*(\w+)\s+\\?\S*\bu_rinv(?:_rsv_\d\d)?\s*\(', text, re.M)
    if not got:
        raise Refused(f'no cell named u_rinv in {netlist.name}: trace the polarity instead')
    if [g for g in got if not g.startswith('BUF')] or len(got) != 1:
        raise Refused(f'u_rinv is {got} in {netlist.name}')
    return f'u_rinv is {got[0]} in {netlist.name} {sha(netlist.read_bytes())[:12]}'


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('kit', type=Path)
    ap.add_argument('--netlist', type=Path)
    a = ap.parse_args(argv)
    try:
        print('SLICE-RESET GREEN ' + (after_synthesis(a.kit, a.netlist) if a.netlist else exchange(a.kit)))
        return 0
    except (Refused, OSError, ValueError) as e:
        print(f'SLICE-RESET REFUSED {e}')
        return 1


if __name__ == '__main__':
    sys.exit(main())
