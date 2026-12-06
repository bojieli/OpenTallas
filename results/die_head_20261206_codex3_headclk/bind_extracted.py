"""Bind routed die-clock tap rows only after checking every local ODB pin site."""
import argparse
import hashlib
import json
import re
from pathlib import Path
from statistics import median

TAP = re.compile(r'clk(?:_[tc]\d+)?\Z')
LATENCY = re.compile(
    r'^set_clock_latency -source (?:-(?:early|late) )?-clock clk [-+0-9.]+ '
    r'\[get_ports (?:\{([^}]+)\}|([^\]\s]+))\]$')
PARTS = {'lep0N': (68, (7784.64, 14999.04)),
         'lep0N_h': (152, (8640.0, 14999.04))}
TOLERANCE_PS = 10.0

def load(path):
    return json.loads(path.read_text())

def digest(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()

def replace_rows(source, offsets, require_existing):
    lines = []
    previous = set()
    for line in source.splitlines():
        match = LATENCY.fullmatch(line)
        if match:
            names = (match[1] or match[2]).split()
            if not all(TAP.fullmatch(name) and name in offsets for name in names):
                raise ValueError(f'unexpected clk latency row: {line}')
            previous.update(names)
        else:
            if line.startswith('set_clock_latency -source ') and '-clock clk ' in line:
                raise ValueError(f'unrecognized clk latency row: {line}')
            lines.append(line)
    if require_existing and previous != set(offsets):
        raise ValueError(f'existing SDC tap coverage differs: {sorted(set(offsets) ^ previous)}')
    lines.append('# Measured, site-checked die clock offsets from detailed-route RCX.')
    for port, center in sorted(offsets.items()):
        for edge, delay in [('early', -TOLERANCE_PS), ('late', TOLERANCE_PS)]:
            lines.append(f'set_clock_latency -source -{edge} -clock clk '
                         f'{center + delay:.4f} [get_ports {{{port}}}]')
    return '\n'.join(lines) + '\n'

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('part', choices=PARTS)
    parser.add_argument('clock', type=Path)
    parser.add_argument('physical_pins', type=Path)
    parser.add_argument('odb', type=Path)
    parser.add_argument('source_kit', type=Path)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    treefile = args.clock.parent / 'kit/clock/tree.json'
    routed_clock = args.clock / 'combo_drt.odb'
    if not routed_clock.stat().st_size:
        raise ValueError('empty detailed-route parent ODB')
    tree = load(treefile)
    physical = load(args.physical_pins)
    sites = {tap['tap']: tap['xy'] for tap in tree['taps'] if tap['part'] == args.part}
    expected_count, origin = PARTS[args.part]
    if len(sites) != expected_count or set(sites) != set(physical):
        raise ValueError(f'tap coverage differs: {sorted(set(sites) ^ set(physical))}')
    for tap, boxes in physical.items():
        if len(boxes) != 1:
            raise ValueError(f'{tap} must have one physical rectangle, found {len(boxes)}')
        layer, x0, y0, x1, y1 = boxes[0]
        center = (origin[0] + (x0 + x1) / 2, origin[1] + (y0 + y1) / 2)
        if sum(abs(a - b) for a, b in zip(center, sites[tap])) > 0.002:
            raise ValueError(f'{tap}: detailed-route pin {layer} {center} vs die tree {sites[tap]}')

    args.output.mkdir(parents=True, exist_ok=True)
    manifest = {}
    for entry in (args.clock / 'extracted.sha256').read_text().splitlines():
        sha, filename = entry.split(maxsplit=1)
        manifest[Path(filename).resolve()] = sha
    sources = [treefile, routed_clock]
    for corner in ('TT', 'FF'):
        sources.extend([args.clock / f'tap_arrivals_{corner}.json',
                        args.clock / f'combo_{corner}.spef'])
    hashes = {path: digest(path) for path in sources}
    if any(manifest.get(path.resolve()) != sha for path, sha in hashes.items()):
        raise ValueError('clock sample, SPEF, tree or routed ODB differs from completed extraction manifest')
    receipt = {'clock_odb_sha256': hashes[routed_clock], 'tree_sha256': hashes[treefile],
               'partition_odb_sha256': digest(args.odb), 'origin_um': origin,
               'physical_pins': physical, 'die_sites_um': sites, 'corners': {}}
    for corner, name in [('TT', 'constraint.sdc'), ('FF', 'core_taps_ff.sdc')]:
        sample = args.clock / f'tap_arrivals_{corner}.json'
        spef = args.clock / f'combo_{corner}.spef'
        if not spef.stat().st_size:
            raise ValueError(f'empty {corner} extracted SPEF')
        measured = {}
        for row in load(sample)['taps']:
            if row['part'] != args.part:
                continue
            tap = row['port'].removeprefix(f't_{args.part}__')
            if tap in measured:
                raise ValueError(f'duplicate measured tap {tap}')
            if tap not in sites or row.get('xy_um') != sites[tap]:
                raise ValueError(f'{corner} tap arrival at the wrong die site: {tap}')
            measured[tap] = (float(row['early_ps']) + float(row['late_ps'])) / 2
        if measured.keys() != sites.keys():
            raise ValueError(f'{corner} measured tap coverage differs from die tree')
        common = median(value for tap, value in measured.items() if not tap.startswith('clk_c'))
        offsets = {tap: round(value - common, 1) for tap, value in measured.items()}
        output = args.output / name
        output.write_text(replace_rows((args.source_kit / name).read_text(), offsets, True))
        receipt['corners'][corner] = {'sample_sha256': hashes[sample], 'spef_sha256': hashes[spef],
                                      'common_ps': common, 'arrival_ps': measured,
                                      'offset_ps': offsets, 'sdc_sha256': digest(output)}
    (args.output / 'tap_receipt.json').write_text(json.dumps(receipt, indent=2) + '\n')

if __name__ == '__main__':
    main()
