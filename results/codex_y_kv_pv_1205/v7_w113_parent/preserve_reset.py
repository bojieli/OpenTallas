import json,sys
from pathlib import Path
r=Path.cwd()
meta=json.loads((r/'seat_receipt.json').read_bytes());plan=Path(meta['plan'])
d=json.loads(plan.read_bytes()); tree=json.loads((r/'rtl/bound_reset.json').read_bytes())['tree']
seed=Path(sys.argv[1])
assert json.loads((seed/'bound_native_reset.json').read_bytes())['tree']==tree
q=d['partition_types']['kv3_pv_v7']['clock']['landing_contract']
q['collector_tree']=tree
plan.write_text(json.dumps(d,separators=(',',':'))+'\n')
print('restored bound native relays',len(tree['relays']))
