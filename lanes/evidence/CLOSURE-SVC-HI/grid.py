import json,collections,sys
p=json.load(open('/tmp/claude-svchi/plan.json'))
pt=p['partition_types']
def show(k):
    t=pt[k];W,H=t['outline_um']
    cs=[c for c in t['hard_cores']]
    byrow=collections.defaultdict(list)
    for c in cs:
        x,y=c['origin_um'];w,h=c['outline_um']
        byrow[round(y,1)].append((round(x,2),round(x+w,2),c['module'].replace('ot_s81c_','').replace('ot_hdc_v41x_','').replace('dsdv_svc_','').replace('ot_s81_','')[:8],round(h,1),c.get('orient')))
    print('==',k[4:],W,H)
    for y in sorted(byrow):
        r=sorted(byrow[y]); s=''
        prev=0
        for a,b,m,h,o in r:
            s+=f" <{a-prev:.1f}> {m}[{a:.0f}-{b:.0f}]{o if o!='R0' else ''}"
            prev=b
        s+=f" <{W-prev:.1f}>"
        print(f" y{y:7.1f} h{r[0][3]:6.1f}:{s}")
    # bus summary
    for b in t.get('buses',[]):
        if b.get('width',0)>=400: print('   bus',b.get('name'),b.get('dir'),b.get('face'),b.get('width'),b.get('window_um'),b.get('layers'),b.get('kind'))
for k in sys.argv[1:]: show('svc_'+k)
