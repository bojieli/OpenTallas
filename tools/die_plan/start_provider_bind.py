#!/usr/bin/env python3
"""Join emitted physical START providers to a bound die without adding logic or cycles.

The resulting public top replaces external pst_* inputs with the actual
registered provider instance. Its stage clocks remain explicit clock inputs,
driven by start_stage_emit's patched ctree outputs in physical integration.
"""
import argparse
import json
import re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import die_port_bind as D


class ProviderError(ValueError):
    pass


def _module(text, name):
    matches = [m for m in D.parse_modules(text, '<provider-bind>') if m.name == name]
    if len(matches) != 1:
        raise ProviderError(f'expected one definition of {name}, found {len(matches)}')
    return matches[0]


def integrate(top_text, top, provider_text, stages, reset_port):
    """Return successor top text and wiring receipt; original inputs are never mutated."""
    if stages.get('schema') != 'ot_start_stages/1':
        raise ProviderError('unknown START-stage manifest schema')
    original = _module(top_text, top)
    provider = _module(provider_text, 'ot_die_start_stages')
    if original.params:
        raise ProviderError('bound die top must have resolved parameters')
    clock_ports = [s['clock_port'] for s in stages['stages']]
    if len(set(clock_ports)) != len(clock_ports):
        raise ProviderError('duplicate physical stage clock ports')
    ins = sorted({e['net'] for e in stages['die_inputs']})
    outs = sorted({e['net'] for e in stages['die_outputs']})
    reset_inputs=[e['net'] for e in stages.get('reset_inputs',[])]
    virtual_root=any(s.get('root') for s in stages['stages'])
    global_reset=not stages.get('reset_wave') or virtual_root
    expected = {**({'rst_raw_n':'input'} if global_reset else {}), **dict.fromkeys(clock_ports+ins+reset_inputs,'input'), **dict.fromkeys(outs,'output')}
    if set(provider.ports) != set(expected):
        raise ProviderError('provider source header differs from physical stage manifest')
    for name, direction in expected.items():
        dr, ranges = provider.ports[name]
        if dr != direction or ranges not in ([], [('0', '0')]):
            raise ProviderError(f'provider port direction/width mismatch: {name}')
    if reset_port not in original.ports or original.ports[reset_port] != ('input', []):
        raise ProviderError(f'raw reset must be an existing scalar input: {reset_port}')
    actual_pst = {n for n in original.ports if n.startswith('pst_')}
    if actual_pst != set(outs):
        raise ProviderError(f'provider outputs do not cover bound START inputs: missing {sorted(actual_pst-set(outs))[:5]}, '
                            f'extra {sorted(set(outs)-actual_pst)[:5]}')
    for name in outs:
        if original.ports[name] != ('input', []):
            raise ProviderError(f'provider target is not a scalar bound input: {name}')
    for name in ins+reset_inputs:
        if original.ports.get(name) != ('output', []):
            raise ProviderError(f'provider parent START source is not a bound output: {name}')
    if set(clock_ports) & set(original.ports):
        raise ProviderError('stage clock port already exists in the bound top')
    private = top + '__without_start_provider'
    if re.search(r'\bmodule\s+' + re.escape(private) + r'\b', top_text):
        raise ProviderError('private top name already exists')
    renamed, n = re.subn(r'(\bmodule\s+)' + re.escape(top) + r'\b', lambda m: m[1] + private, top_text)
    if n != 1:
        raise ProviderError('bound top definition is not unique')
    renamed = re.sub(r'(\bendmodule\s*:\s*)' + re.escape(top) + r'\b', lambda m: m[1]+private, renamed)
    public = [n for n in original.order if n not in outs] + clock_ports
    lines = [f'// GENERATED physical START-provider join: no added logic/cycles; clocks supplied by patched ctree.',
             f'module {top} (\n    ' + ',\n    '.join(public) + '\n);']
    for name in public:
        dr, ranges = original.ports[name] if name in original.ports else ('input', [])
        width = ''.join(f'[{a}:{b}]' for a, b in ranges)
        lines.append(f'    {dr} wire {width} {name};')
    lines += [f'    wire {name};' for name in outs]
    lines.append(f'    {private} u_bound (' + ', '.join(f'.{n}({n})' for n in original.order) + ');')
    binds = {**({'rst_raw_n':reset_port} if global_reset else {}), **{n:n for n in clock_ports+ins+outs+reset_inputs}}
    lines.append('    ot_die_start_stages u_start_provider (' + ', '.join(f'.{n}({binds[n]})' for n in provider.order) + ');')
    lines.append('endmodule')
    receipt = dict(form='physical_start_provider_join', top=top, private_top=private,
                   provider='ot_die_start_stages', stage_clock_inputs=clock_ports, driven_start_inputs=outs,
                   parent_start_outputs=ins, reset_port=reset_port, logical_cycles_added=0,
                   physical_stage_count=len(stages['stages']), physical_flops=stages['counts']['flops'],
                   physical_timing='NOT RUN: clock/load/phase gates must run on the integrated physical source')
    return renamed + '\n' + '\n'.join(lines) + '\n', receipt


def _body_uses(body, name):
    """uses of a net in a module body = occurrences as a whole identifier, minus its own declaration line."""
    n = 0
    for line in body.split('\n'):
        if re.match(r'\s*(?:input|output|wire)\b[^;]*\b' + re.escape(name) + r'\s*;\s*$', line):
            continue
        n += len(re.findall(r'(?<![\w$])' + re.escape(name) + r'(?![\w$])', line))
    return n


def undo_wavefront_join(joined_top_text, top, outs, clock_ports, header_order):
    """Independent inverse of integrate_wavefront on the TOP module text only (no provider module): put the pst_* inputs
    back, drop the stage clock inputs and the provider instance.  Equal to the original top text <=> the join changed
    nothing but the drivers of the pst_* nets, i.e. every non-START gate, wire and pin of the bound top is the same text."""
    m = re.search(r'\bmodule\s+' + re.escape(top) + r'\b', joined_top_text)
    e = joined_top_text.find('endmodule', m.end())
    body = joined_top_text[m.end():e]
    head = re.match(r'(\s*(?:#\s*\([^)]*\)\s*)?\()([^;]*?)(\)\s*;)', body, re.S)
    rest = body[head.end():]
    for c in clock_ports:
        rest = rest.replace(f'    input wire {c};\n', '', 1)
    for n in outs:
        rest = re.sub(r'^(\s*)wire ' + re.escape(n) + r';', r'\1input wire ' + n + ';', rest, count=1, flags=re.M)
    rest = re.sub(r'    // GENERATED physical START-provider join[^\n]*\n    ot_die_start_stages u_start_provider \([^\n]*\);\n', '', rest, count=1)
    return joined_top_text[:m.end()] + head.group(1) + ', '.join(header_order) + head.group(3) + rest + joined_top_text[e:]


def integrate_wavefront(top_text, top, provider_text, stages):
    """S81 die-wavefront form: stage resets are existing INTERNAL nets of the bound top (rstw_*), so the provider is
    instantiated inside the top.  pst_* inputs become wires driven by the provider, stage clocks become top inputs.
    Fails (ProviderError) if any provider input or any START input of a part would stay open or undriven."""
    if stages.get('schema') != 'ot_start_stages/1' or stages.get('reset_form') != 'die_wavefront':
        raise ProviderError('wavefront join needs an ot_start_stages/1 manifest with reset_form die_wavefront')
    original = _module(top_text, top)
    provider = _module(provider_text, 'ot_die_start_stages')
    clock_ports = [s['clock_port'] for s in stages['stages']]
    clock_ports += [f"t_st_{r['id']}__clk" for s in stages['stages'] for r in s.get('reset_relays') or []]   # one flop each, own tap
    if len(set(clock_ports)) != len(clock_ports):
        raise ProviderError('duplicate physical stage clock ports')
    wnet = {}
    for s in stages['stages']:
        src = s.get('reset_source')
        if not src:
            raise ProviderError(f"stage {s['id']} has no reset source: its reset input would stay open")
        if wnet.setdefault(s['reset_port'], src['net']) != src['net']:
            raise ProviderError(f"reset port {s['reset_port']} maps to two nets")
    outs = sorted({e['net'] for e in stages['die_outputs']})
    expected = {**dict.fromkeys(clock_ports + list(wnet), 'input'), **dict.fromkeys(outs, 'output')}
    if set(provider.ports) != set(expected):
        missing = sorted(set(expected) ^ set(provider.ports))[:5]
        raise ProviderError(f'provider source header differs from the manifest: {missing}')
    for name, direction in expected.items():
        dr, ranges = provider.ports[name]
        if dr != direction or ranges not in ([], [('0', '0')]):
            raise ProviderError(f'provider port direction/width mismatch: {name}')
    actual_pst = {n for n in original.ports if n.startswith('pst_')}
    if actual_pst != set(outs):
        raise ProviderError(f'provider outputs do not cover bound START inputs: missing {sorted(actual_pst - set(outs))[:5]}, '
                            f'extra {sorted(set(outs) - actual_pst)[:5]}')
    if any(original.ports[n] != ('input', []) for n in outs):
        raise ProviderError('a bound START input is not a scalar input')
    if set(clock_ports) & set(original.ports):
        raise ProviderError('stage clock port already exists in the bound top')
    m = re.search(r'\bmodule\s+' + re.escape(top) + r'\b', top_text)
    e = top_text.find('endmodule', m.end()) if m else -1
    if e < 0 or re.search(r'\bmodule\s+' + re.escape(top) + r'\b', top_text[e:]):
        raise ProviderError('bound top definition is not unique')
    body = top_text[m.end():e]
    for net in sorted(set(wnet.values())):
        if len(re.findall(r'^\s*wire\s+' + re.escape(net) + r'\s*;', body, re.M)) != 1:
            raise ProviderError(f'reset net {net} is not declared once in the bound top')
        drivers = (len(re.findall(r'\.rst_o_\d+\s*\(\s*' + re.escape(net) + r'\s*\)', body))
                   + len(re.findall(r'\bassign\s+' + re.escape(net) + r'\b', body)))
        if drivers != 1:
            raise ProviderError(f'reset net {net} has {drivers} drivers in the bound top')
    head = re.match(r'(\s*(?:#\s*\([^)]*\)\s*)?\()([^;]*?)(\)\s*;)', body, re.S)
    if not head:
        raise ProviderError('bound top header not recognised')
    for n in outs:   # the port list does not count as a load
        if not _body_uses(body[head.end():], n):
            raise ProviderError(f'bound START input {n} has no load in the top: it would stay open')
    order = [x.strip() for x in head.group(2).split(',')]
    if order != original.order:
        raise ProviderError('bound top header differs from its parsed port order')
    keep = [n for n in order if n not in outs] + clock_ports
    rest = body[head.end():]
    for n in outs:
        rest, k = re.subn(r'^(\s*)input\s+wire\s+' + re.escape(n) + r'\s*;', r'\1wire ' + n + ';', rest, count=1, flags=re.M)
        if k != 1:
            raise ProviderError(f'declaration of {n} not found as one "input wire {n};" line')
    decl = ''.join(f'    input wire {c};\n' for c in clock_ports)
    binds = {**{c: c for c in clock_ports}, **wnet, **{n: n for n in outs}}
    inst = ('    // GENERATED physical START-provider join (S81 die wavefront reset): no added logic or cycles.\n'
            '    ot_die_start_stages u_start_provider (' + ', '.join(f'.{n}({binds[n]})' for n in provider.order) + ');\n')
    new_top = top_text[:m.end()] + head.group(1) + ', '.join(keep) + head.group(3) + decl + rest + inst + top_text[e:]
    if undo_wavefront_join(new_top, top, outs, clock_ports, order) != top_text:
        raise ProviderError('joined top differs from the bound top outside the START nets (non-START text changed)')
    final = _module(new_top, top)
    if set(final.ports) != (set(original.ports) - set(outs)) | set(clock_ports) or any(n.startswith('pst_') for n in final.ports):
        raise ProviderError('joined top ports differ from the expected set')
    receipt = dict(form='physical_start_provider_join_wavefront', top=top, provider='ot_die_start_stages',
                   stage_clock_inputs=len(clock_ports), driven_start_inputs=len(outs), reset_nets=len(set(wnet.values())),
                   reset_ports=len(wnet), open_inputs=0, logical_cycles_added=0,
                   physical_stage_count=len(stages['stages']), physical_flops=stages['counts']['flops'],
                   non_start_text_identical=True,
                   physical_timing='NOT RUN: clock/load/phase gates must run on the integrated physical source')
    return new_top.rstrip('\n') + '\n\n' + provider_text, receipt


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('top_source'); ap.add_argument('--top', required=True)
    ap.add_argument('--provider', required=True); ap.add_argument('--stages', required=True)
    ap.add_argument('--reset-port'); ap.add_argument('--out', required=True)
    a = ap.parse_args(argv)
    doc = json.loads(Path(a.stages).read_text())
    if doc.get('reset_form') == 'die_wavefront':
        text, receipt = integrate_wavefront(Path(a.top_source).read_text(), a.top, Path(a.provider).read_text(), doc)
    else:
        if not a.reset_port:
            ap.error('--reset-port is required unless the manifest is a die_wavefront one')
        text, receipt = integrate(Path(a.top_source).read_text(), a.top, Path(a.provider).read_text(), doc, a.reset_port)
    out = Path(a.out); out.parent.mkdir(parents=True, exist_ok=True); out.write_text(text)
    out.with_suffix('.json').write_text(json.dumps(receipt, indent=1))
    print(json.dumps({k:v for k,v in receipt.items() if not isinstance(v,list)}))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
