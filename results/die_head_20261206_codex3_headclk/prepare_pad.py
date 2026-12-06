"""Prepare a private R clock padding candidate from the measured split geometry."""
import json
from pathlib import Path
from statistics import median

lane = Path(__file__).resolve().parent
fleet = lane.parent.parent
source = lane / 'input'
rows = json.loads((source / 'tap_site_receipt.json').read_text())
original = json.loads((source / 'args.json').read_text())
step_ps = 26
target_ps = 140
glue = {tap: entry['offset_row']['TT'] for tap, entry in rows.items()
        if tap == 'clk' or tap.startswith('clk_t')}
assert len(glue) == 66 and set(rows) - set(glue) == {'clk_c0', 'clk_c1'}
padding = {tap: max(0, round((target_ps - offset) / step_ps))
           for tap, offset in glue.items()}
new_median = median(offset + step_ps * padding[tap] for tap, offset in glue.items())
for tap in sorted(set(rows) - set(glue)):
    padding[tap] = round((new_median - median(glue.values())) / step_ps)
padfile = lane / 'r_pad.json'
padfile.write_text(json.dumps({'pad': {f't_lep0N__{tap}': count
                                      for tap, count in padding.items() if count}},
                              indent=2) + '\n')
argv = [a.replace(str(fleet / 'CODEX2-HEAD/clock'), str(source))
        .replace(str(fleet / 'CODEX2-HEAD/rebind'), str(source / 'rebind'))
        for a in original]
argv[argv.index('--out') + 1] = str(lane / 'kit')
argv += ['--tree-json', str(source / 'kit/clock/tree.json'), '--tap-pad', str(padfile)]
(lane / 'pad_argv.json').write_text(json.dumps(argv, indent=2) + '\n')
print(f'ESTIMATE target {target_ps} ps, nominal stage {step_ps} ps, '
      f'{sum(padding.values())} pads across {sum(bool(n) for n in padding.values())} taps')
