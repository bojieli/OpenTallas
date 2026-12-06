import argparse
import json
from pathlib import Path
import re
import sys

sys.path.insert(0, '/work')
import merged_gds_drc as merged

KIT = Path('/work')
OUT = KIT / 'merged_gds_drc'
OUT.mkdir(exist_ok=True)
plan = merged.kit_plan(KIT)
filled = {master for master, _ in plan['cores']}
missing_logic = sorted(
    name for lef in plan['lefs']
    if (name := merged.macro_name(lef)) not in filled
    and not re.search(merged.NESTED_MAY_BE_EMPTY, name)
)
if missing_logic:
    problem = f'Logic macro layout missing for {missing_logic}'
    (OUT / 'verdict.json').write_text(json.dumps({'verdict': 'ERROR', 'problems': [problem]}) + '\n')
    raise SystemExit(problem)

options = dict(kit=str(KIT), out=str(OUT), image=merged.IMAGE if hasattr(merged, 'IMAGE') else 'openroad/orfs:asap7lock',
               halo_um=1.0, mem_gb=48, local=True, deck='beol', hier=False)
if plan['required']:
    raise SystemExit(merged.kit_run(argparse.Namespace(**options)))

if not plan['parent_def'] or not plan['design']:
    raise SystemExit('Expected the routed 6_final.def and kit DESIGN_NAME')
options.update(parent_def=plan['parent_def'], design=plan['design'], lef=plan['lefs'],
               core=[f'{master}={gds}' for master, gds in plan['cores']],
               allow_empty=plan['allow_empty'])
raise SystemExit(merged.run(argparse.Namespace(**options)))
