from collections import Counter
import csv,odb
db=odb.dbDatabase.create(); odb.read_db(db,'/seed/run/results/asap7/dp_kv3_pv_v7/base/5_1_grt.odb')
b=db.getChip().getBlock(); dbu=b.getDbUnitsPerMicron()
rows=list(csv.DictReader(open('/out/targets.tsv'),delimiter='\t'))
counts=Counter(); stats=Counter(); insts={}
for r in rows:
 n=b.findNet(r['net'])
 if not n:counts['source_net_missing']+=1; continue
 counts['source_net_present']+=1
 for t in n.getITerms():
  i=t.getInst(); box=i.getBBox(); m=i.getMaster()
  if box.yMin()>22000 or box.xMin()<500000:continue
  if m.isBlock() or i.isDoNotTouch() or str(n.getSigType())=='CLOCK':continue
  typ=(str(i.getPlacementStatus()),m.getName().split('_ASAP7')[0],i.getName().split('/')[0])
  stats[typ]+=1
  row=insts.setdefault(i.getName(),[str(i.getPlacementStatus()),m.getName(),box.xMin(),box.yMin(),box.getDX(),box.getDY(),0,set()])
  row[-2]+=int(r['markers']);row[-1].add(r['net'])
with open('/out/instances.tsv','w') as f:
 print('inst','status','master','x','y','w','h','weight','marked_nets',sep='\t',file=f)
 for name,row in sorted(insts.items(),key=lambda it:(-it[1][-2],it[0])):print(name,*row[:-1],','.join(sorted(row[-1])),sep='\t',file=f)
print('source nets',dict(counts),'physical instances',len(insts),'classes',stats.most_common(15),flush=True)
