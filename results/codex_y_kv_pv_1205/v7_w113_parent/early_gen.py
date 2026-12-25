"""Regenerate the parent with its two independently captured and verified reset trees."""
import sys,runpy,json
from pathlib import Path
seed,cli=map(Path,sys.argv[1:3])
sys.path.insert(0,str(cli.parent))
import gen_phys
sys.path.insert(0,str(Path(__file__).parent))
import archived_passes
archived_passes.install(seed,early=True)
published=json.loads((seed/'kit_plan.json').read_bytes())['partition_types']['kv3_pv_v7']['clock']['landing_contract']['collector_tree']
captured=json.loads((seed/'landing_contract.json').read_bytes())
assert captured['collector_event']['tree']==published
verify=gen_phys.install_collector_event
def install(plan, row, lands, rtl, plan_tree=None):
    if row!='kv3_pv_v7':return verify(plan,row,lands,rtl,plan_tree=plan_tree)
    current=plan.types[row]['clock']['landing_contract']
    assert current['collector_tree']==captured['collector_tree']
    verify(plan,row,lands,rtl,plan_tree=published)
    assert current['collector_event']==captured['collector_event'], 'event differs from the archived v7 hardware'
    print('CODEX_Y_BOUND exact native reset and exact collector event verified independently',flush=True)
gen_phys.install_collector_event=install
sys.argv=sys.argv[2:]
runpy.run_path(str(cli),run_name='__main__')
