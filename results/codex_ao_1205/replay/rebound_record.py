from pathlib import Path
import json
r=Path('work/results/codex_ao_1205')
suite=json.loads((r/'parent_rebind.json').read_text())
master='slw_su_l0__cl1a1c1f8f'
p=suite['parents'][master]
assert p['meets_internal_timing']
record=dict(element=master,scope='Q4 internal register timing on explicit flat rebind',
            verdict='INTERNAL_TIMING_PASS', period_ps=suite['period_ps'],
            routed_odb_sha256=p['hardware']['odb_sha256'],source_signoff_sha256=p['hardware']['signoff_sha256'],
            child_odb_bindings=suite['child_odb_bindings'], timing=p['timing'],
            route={k:p['hardware'][k] for k in ['router_drc','router_source','router_json_sha256','fresh_final_odb_drc','fresh_report_sha256']},
            merged_drc=suite['merged_drc'],equivalence=suite['equivalence'])
out=r/'rebound'/'signoff.json'
out.parent.mkdir(exist_ok=True)
out.write_text(json.dumps(record,indent=2)+'\n')
