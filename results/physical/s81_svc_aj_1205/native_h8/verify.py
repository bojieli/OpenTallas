from pathlib import Path
import re,json,sys
d=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent
oracle=json.loads((d/'oracle.json').read_text())
assert oracle['status']=='PASS' and oracle['checked_fp32_fields']==1024
fields=[int(s,16) for s in oracle['expected_pv_by_head']]
body=sum(word << (32*i) for i,word in enumerate(fields))
hits=re.findall(r'^AJ_NATIVE_WORD case(\d+) index(\d+) relative(\d+) data([a-fA-F0-9]+)$',(d/'run.log').read_text(),re.M)
assert len(hits)==80
for pos,(case,index,cycle,data) in enumerate(hits):
    row,i=divmod(pos,40)
    assert (int(case),int(index),int(cycle))==(row,i,215+i),(case,index,cycle)
    expect=(1<<512)|((i//5)<<64) if i%5==0 else body
    assert int(data,16)==expect,(row,i,hex(int(data,16)),hex(expect))
print('AJ_NATIVE_ORACLE PASS 80 serialized words, both GO phases, first=215 last=254')
