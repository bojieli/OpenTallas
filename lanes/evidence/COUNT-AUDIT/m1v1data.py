#!/usr/bin/env python3
# COUNT: writes lanes/{M1V1-RESULTS,PARENT-CORES,TIMING-HOLD}.tsv from the census outputs (inputs of three_numbers.py). Re-run as results come.
import os,sys,time
S='/srv/opentallas-scratch2/claude/COUNT/simout/';L=os.path.expanduser('~/coord/lanes/')
g={'__name__':'gen'};src=open(S+'three.py').read().split('rows=[]\nfor t in T:')[0]
sys.argv=['x','/dev/null'];exec(src,g)
now=time.strftime('%Y-%m-%d %H:%M')
def put(n,head,rows):
    p=L+n;open(p+'.tmp','w').write('# %s COUNT. %s\n'%(now,head)+''.join('\t'.join(r)+'\n' for r in rows));os.replace(p+'.tmp',p);print(n,len(rows))
put('M1V1-RESULTS.tsv','db_sha12\tdirty|clean\tdetail (clean = four M1/V1 rules 0, deck b418059d58de, planted control)',
    sorted((s,'dirty',v) for s,v in g['dirty'].items())+sorted((s,'clean','b418, control PASS') for s in g['clean'] if s not in g['dirty']))
put('PARENT-CORES.tsv','die\tunit\tcore_sha12 list',[(d,u,','.join(g['core_db'].get(c,'none') for c in cs)) for (d,u),cs in sorted(g['CORES'].items())])
hold=[]
for t in g['T']:
    k=(t['die'],t['unit']);r=g['EX'].get(k,'')
    if t['signed']!='yes' and r and g['drc_only'](r) and t['unit'] in g['ACK']:
        o=g['record'](t)
        if o is not None and o.get('verdict') not in ('SIGNED','LOCAL_PASS_NEEDS_PARENT'): hold.append((*k,'record verdict %s'%o.get('verdict')))
put('TIMING-HOLD.tsv','die\tunit\treason (signature removed for DRC only, but the record does not show timing pass)',hold)
