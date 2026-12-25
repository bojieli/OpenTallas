import json,glob,os,hashlib,shutil,gzip
S=os.path.dirname(os.path.abspath(__file__))
P='/home/ubuntu/signed-export-1114/_ff-exact-1205'
jobs={j['id']:j for j in json.load(open(S+'/jobs.json'))}
rows=[]
for i,j in sorted(jobs.items()):
    first = ('rom_elem' in i or 't51' in i)
    d=f"{S}/{'regen_out' if first else 'regen_out2'}/{i}"
    if not os.path.exists(d+'/compare.json') or not os.path.exists(d+'/out_ff.lib.gz'): continue
    c=json.load(open(d+'/compare.json'))
    meta=json.load(open(d+'/job.json')) if os.path.exists(d+'/job.json') else {}
    data=gzip.open(d+'/out_ff.lib.gz','rb')
    h=hashlib.sha256()
    for b in iter(lambda:data.read(1<<22),b''): h.update(b)
    assert h.hexdigest()==c['new_ff_sha'],i
    ok = c['arcs_tt_matched']>=0.999*c['arcs_old'] and c['tt_max_abs_diff_ps']<=0.01 and 0.6<c['ratio']<0.85
    od=f"{P}/{j['mod']}/{j['old_ff_sha'][:12]}"; os.makedirs(od,exist_ok=True)
    dst=f"{od}/{j['mod']}_ff.lib.gz"
    if not os.path.exists(dst): shutil.copyfile(d+'/out_ff.lib.gz',dst)
    for f in ('compare.json','regen_FF.log','regen_TT.log','clocks.sdc'):
        if os.path.exists(f"{d}/{f}") and not os.path.exists(f"{od}/{f}"): shutil.copyfile(f"{d}/{f}",f"{od}/{f}")
    rows.append([j['mod'],j['old_ff_sha'] if 'old_ff_sha' in j else '',j['tt_sha'],c['new_ff_sha'],meta.get('odb_sha256',''),j['rec'] or '',str(c['arcs_tt_matched']),str(c['arcs_old']),str(c['tt_max_abs_diff_ps']),str(c['ratio']),str(c['ffmtt_med_ps']),'OK' if ok else 'CHECK',os.path.relpath(dst,'/home/ubuntu/signed-export-1114')])
hdr='# module\told_ff_sha256\ttt_sha256\tnew_ff_sha256\todb_sha256\trecord\ttt_arcs_matched\ttt_arcs\ttt_max_diff_ps\tff_over_tt\tff_minus_tt_med_ps\tstate\tpath_under_signed_export'
txt=hdr+'\n'+''.join('\t'.join(r)+'\n' for r in rows)
open(S+'/manifest.tsv','w').write(txt)
os.makedirs(P,exist_ok=True); open(P+'/MANIFEST.tsv','w').write(txt)
for r in rows: print(r[0][:50].ljust(50),r[3][:12],r[6],'/',r[7],r[8],r[9],r[10],r[11])
print(len(rows))
