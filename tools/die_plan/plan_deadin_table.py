"""plan_deadin_table.py ROOT ASBUILT PLAN PROOF OUT.json   (SVC-RTL 12-25)
ROOT-relative PROOF.  For every dead-input declaration of the plan: its exact path and the complete new declaration under PROOF.
Checks the changed plan with the bind's own reader (dead_inputs.ProvenDead).  Changes neither plan nor as-built."""
import copy, hashlib, importlib.util, json, os, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from complete_params import complete
root, asb, plan, rel, out = Path(sys.argv[1]).resolve(), sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5]
spec = importlib.util.spec_from_file_location('dead_inputs', Path(__file__).with_name('dead_inputs.py'))
DI = importlib.util.module_from_spec(spec); spec.loader.exec_module(DI)
m, p, n = json.load(open(asb)), json.load(open(plan)), json.load(open(root / rel))
if n['verdict'] != 'PASS' or n['defines'] != m['defines']:
    sys.exit('the proof is not a PASS under exactly the defines of the as-built')
bare = lambda d: json.dumps({k: v for k, v in d.items() if k not in ('proof', 'module_sha256')}, sort_keys=True)
q, rows = copy.deepcopy(p), []
complete([d for t in q['partition_types'].values() for d in t.get('dead_inputs') or []], root, m['defines'])
for tn, t in q['partition_types'].items():
    for i, d in enumerate(t.get('dead_inputs') or []):
        hit = [DI.plan_declaration(r, rel) for r in n['declarations'] if (tn == r['partition_type'] or tn.startswith(r['partition_type'] + '_')) and bare(DI.plan_declaration(r, rel)) == bare(d)]
        if len({json.dumps(h, sort_keys=True) for h in hit}) != 1:
            sys.exit(f'{tn}.dead_inputs[{i}] {d["module"]}: {len(hit)} matching rows in the proof')
        t['dead_inputs'][i] = hit[0]
        rows.append(dict(path=f'partition_types.{tn}.dead_inputs[{i}]', old=p['partition_types'][tn]['dead_inputs'][i], new=hit[0]))
m['dead_input_proofs'], m['dead_input_reproofs'] = [rel], []
k = DI.ProvenDead(m, root, q['partition_types'])
sha = lambda f: hashlib.sha256(open(f, 'rb').read()).hexdigest()
json.dump(dict(plan_sha256=sha(plan), asbuilt_sha256=sha(asb), proof=rel, proof_sha256=sha(root / rel), entries=rows), open(out, 'x'), indent=1)
print(f'PLAN_TABLE OK: {len(rows)} plan entries, {len(k.rows)} rows accepted by the bind check; {sha(out)[:12]} {out}')
