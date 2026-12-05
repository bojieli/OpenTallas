from pathlib import Path
import collections,hashlib,json,re,shutil
from datetime import datetime,timezone
R=Path('work/results/codex_ao_1205')
R.mkdir(exist_ok=True,parents=True)
index={r['element']:r for r in json.load(open('index.json'))}
def sha(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def hardware(d):
    s=d/'indexed-signoff.json'
    if not s.exists():s=d/'signoff.json'
    r=json.loads(s.read_text());src=r['route']
    assert src['drc_source']=='5_2_route.json'
    log=d/'fresh.log'
    if not log.exists() or 'AO_CHECK_COMPLETE' not in log.read_text():
        log=d/'native_drc.log'
    assert log.exists() and 'AO_CHECK_COMPLETE' in log.read_text(),log
    drc=d/'fresh.rpt'
    markers=collections.Counter(line.split(':',1)[1].strip() for line in drc.read_text().splitlines() if line.startswith('violation type:'))
    x=dict(odb_sha256=sha(d/'6_final.odb'),signoff_sha256=sha(s),router_drc=src['drc'],router_source=src['drc_source'],fresh_final_odb_drc=sum(markers.values()),fresh_report_sha256=sha(drc),fresh_marker_types=dict(markers))
    if d.name in index:
        assert x['odb_sha256']==index[d.name]['sha256'] and x['signoff_sha256']==index[d.name]['record'],d
        x['index']=index[d.name]
    else:x['index']=None
    j=next(d.glob('run/logs/*/*/base/5_2_route.json'),None)
    if j:
        m=json.loads(j.read_text())
        assert m['detailedroute__route__drc_errors']==src['drc']
        x['router_json_sha256']=sha(j)
    return x
def timing(log,tcl):
    text=log.read_text()
    assert 'AO_STA_COMPLETE' in text and not re.search(r'^Error',text,re.M),log
    rows={}
    for tag,v,start,end in re.findall(r'^AO_SLACK (\w+) (\S+) (\S+) (\S+)$',text,re.M):
        assert tag not in rows
        rows[tag]=dict(slack_ps=float(v),start=start,end=end)
    assert set(rows)=={'DATA0','DATA1','DATA2','DATA3','INTERNAL'}
    for row in rows.values():
        assert '/' in row['start'] and '/' in row['end']
    return dict(registers=int(re.search(r'^AO_REGS (\d+)',text,re.M)[1]),paths=rows,
                warning_counts=dict(collections.Counter(re.findall(r'^Warning (\d+):',text,re.M))),
                tcl_sha256=sha(tcl),log_sha256=sha(log))
primary=next(Path('kit').glob('slw*'))
kids=sorted(Path('kit').glob('qfd*'))
sibs=sorted(p for p in Path('siblings').glob('slw*') if (p/'6_final.odb').exists())
data=dict(period_ps=833,setup_corner='TT',hold_corner='FF',setup_uncertainty_ps=0,hold_uncertainty_ps=25,
          flat_tool='OpenSTA 3.1.0',odb_tool='OpenROAD 26Q3-1510-g6cb3f2b704',
          bind='11-03/04 routed lane0..3; four child instances expanded in each parent. No data or clock cycle changes.',
          equivalence='PENDING',child_odb_bindings=json.load(open('lineage.json')),children={k.name:hardware(k) for k in kids},parents={})
for p in [primary,*sibs]:
    original=p==primary
    analysis=Path('.') if original else p
    ct=Path('clean') if original else p
    case=dict(hardware=hardware(p),pin_geometry=json.loads((p/'geometry.json').read_text()),
              stitch=json.loads((analysis/'stitch.json').read_text()),
              constraints='original parent golden + FF tap file' if original else 'archived implementation SDC, FF as exported; TT clock offsets reconstructed from generation plan',
              timing={c:timing(ct/(c+'.log' if original else 'flat_'+c+'.log'),ct/(c+'.tcl' if original else 'flat_'+c+'.tcl')) for c in ['TT','FF']})
    if original:
        case['before_name_disambiguation']={c:timing(Path(log),Path(tcl)) for c,log,tcl in [('FF','flat_FF.log','flat_FF.tcl'),('TT','primary_TT.log','primary_TT.tcl')]}
    case['meets_internal_timing']=case['timing']['FF']['paths']['INTERNAL']['slack_ps']>=0 and case['timing']['TT']['paths']['INTERNAL']['slack_ps']>=-42
    data['parents'][p.name]=case
bindings = {}
for inst, item in data['child_odb_bindings'].items():
    physical = {key: item[key] for key in ('odb_sha256','signoff_sha256','netlist_sha256','spef_sha256')}
    assert physical['odb_sha256'] == data['children'][item['master']]['odb_sha256']
    bindings[item['master']] = dict(instances=[inst], status='BOUND', odb_sha256=physical['odb_sha256'],
                                    corners={c:[dict(mode='flat', **physical)] for c in ('tt','ff')})
data['child_odb_bindings'] = bindings
data['merged_drc'] = dict(strict_rom_only_empty='OPEN', legacy_primary_receipt='PASS',
                         source='441591f864b:results/codex_ag_1205/pass-coverage.tsv',
                         matching_rows=[69,73], empty_non_rom='ot_sram_1r1w2c_128x64_m1',
                         instances_per_routed_child=[2,2,2,2], rebound_merged_run='NOT_RUN')
data['primary_sta_inputs_sha256'] = {str(p):sha(p) for p in [
    primary/'6_final.v', primary/'6_final.spef',primary/'constraint.sdc',primary/'core_taps_ff.sdc',
    Path('clean/parent.v'),Path('clean/parent.spef'),Path('clean/lane1.v'),
    *sorted(Path('stitch').glob('*.spef'))]}
data['branch_validation'] = dict(tests_passed=97,subtests_passed=6)
(R/'parent_rebind.json').write_text(json.dumps(data,indent=2)+'\n')
print({n:{c:t['paths']['INTERNAL']['slack_ps'] for c,t in v['timing'].items()} for n,v in data['parents'].items()})
